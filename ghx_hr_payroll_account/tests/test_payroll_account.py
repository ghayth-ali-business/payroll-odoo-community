from datetime import date

from odoo import Command
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestPayrollAccount(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        Account = cls.env['account.account']

        def account(code, name, account_type):
            return Account.create({'code': code, 'name': name, 'account_type': account_type})

        cls.expense = account('GHXP61', 'Salaries', 'expense')
        cls.payable = account('GHXP42', 'Salaries Payable', 'liability_current')
        cls.tax_payable = account('GHXP44', 'Salary Tax Payable', 'liability_current')
        cls.journal = cls.env['account.journal'].create({
            'name': 'Salaries', 'code': 'GHXSL', 'type': 'general', 'company_id': cls.company.id})
        cls.company.ghx_payroll_journal_id = cls.journal

        cls.basic = cls.env.ref('ghx_hr_payroll.hr_rule_basic')
        cls.net = cls.env.ref('ghx_hr_payroll.hr_rule_net')
        cls.tax = cls.env['hr.salary.rule'].create({
            'name': 'Salary Tax', 'code': 'GHXTAX', 'sequence': 150,
            'category_id': cls.env.ref('ghx_hr_payroll.DED').id,
            'amount_select': 'code', 'amount_python_compute': 'result = -categories.BASIC * 0.10',
        })
        cls.basic.account_debit_id = cls.expense
        cls.net.account_credit_id = cls.payable
        cls.tax.account_credit_id = cls.tax_payable
        cls.structure = cls.env['hr.payroll.structure'].create({
            'name': 'Accounting Structure', 'code': 'GHXACC', 'parent_id': False,
            'rule_ids': [Command.set((cls.basic | cls.tax | cls.net).ids)],
        })
        cls.employee = cls.env['hr.employee'].create({'name': 'Posted Employee'})
        cls.env['hr.contract'].create({
            'name': 'Posted Contract', 'employee_id': cls.employee.id, 'wage': 3000.0,
            'struct_id': cls.structure.id, 'date_start': date(2026, 1, 1), 'state': 'open',
        })

    def _payslip(self):
        payslip = self.env['hr.payslip'].create({
            'name': 'June', 'employee_id': self.employee.id, 'contract_id': self.employee.contract_id.id,
            'struct_id': self.structure.id, 'date_from': date(2026, 6, 1), 'date_to': date(2026, 6, 30),
        })
        payslip.compute_sheet()
        return payslip

    @staticmethod
    def _balances(move):
        return {line.account_id.code: line.balance for line in move.line_ids}

    def test_confirming_posts_the_entry(self):
        payslip = self._payslip()
        self.assertEqual(payslip.journal_id, self.journal, 'the salary journal of the company by default')
        self.assertFalse(payslip.move_id, 'a draft payslip has no entry')
        payslip.action_payslip_done()
        move = payslip.move_id
        self.assertEqual(move.state, 'posted')
        self.assertEqual(move.journal_id, self.journal)
        self.assertEqual(move.date, date(2026, 6, 30), 'dated the last day of the period')
        self.assertEqual(self._balances(move), {'GHXP61': 3000.0, 'GHXP44': -300.0, 'GHXP42': -2700.0})
        self.assertEqual(move.line_ids.partner_id, self.employee.work_contact_id)

    def test_the_accounting_date_dates_the_entry(self):
        payslip = self._payslip()
        payslip.accounting_date = date(2026, 7, 2)
        payslip.action_payslip_done()
        self.assertEqual(payslip.move_id.date, date(2026, 7, 2))

    def test_a_refund_posts_the_opposite_entry(self):
        payslip = self._payslip()
        payslip.action_payslip_done()
        payslip.refund_sheet()
        refund = payslip.refund_ids
        self.assertEqual(refund.move_id.state, 'posted')
        self.assertEqual(self._balances(refund.move_id), {'GHXP61': -3000.0, 'GHXP44': 300.0, 'GHXP42': 2700.0})

    def test_cancelling_reverses_the_entry(self):
        payslip = self._payslip()
        payslip.action_payslip_done()
        move = payslip.move_id
        payslip.action_payslip_cancel()
        self.assertFalse(payslip.move_id)
        reversal = self.env['account.move'].search([('reversed_entry_id', '=', move.id)])
        self.assertEqual(reversal.state, 'posted')
        self.assertEqual(self._balances(reversal), {'GHXP61': -3000.0, 'GHXP44': 300.0, 'GHXP42': 2700.0})

    def test_an_unbalanced_structure_needs_an_adjustment_account(self):
        self.net.account_credit_id = False
        payslip = self._payslip()
        with self.assertRaises(UserError):
            payslip.action_payslip_done()
        adjustment = self.env['account.account'].create({
            'code': 'GHXP49', 'name': 'Payroll Adjustment', 'account_type': 'liability_current'})
        self.journal.default_account_id = adjustment
        payslip.action_payslip_done()
        self.assertEqual(self._balances(payslip.move_id)['GHXP49'], -2700.0)

    def test_no_accounts_no_entry(self):
        (self.basic | self.tax | self.net).write({'account_debit_id': False, 'account_credit_id': False})
        payslip = self._payslip()
        payslip.action_payslip_done()
        self.assertEqual(payslip.state, 'done')
        self.assertFalse(payslip.move_id, 'a company that does not post its payroll confirms its payslips')

    def test_the_batch_gives_its_journal(self):
        other_journal = self.journal.copy({'code': 'GHXS2'})
        batch = self.env['hr.payslip.run'].create({
            'name': 'June', 'date_start': date(2026, 6, 1), 'date_end': date(2026, 6, 30),
            'journal_id': other_journal.id})
        self.env['hr.payslip.employees'].create({'employee_ids': [Command.set(self.employee.ids)]}).with_context(
            active_id=batch.id).compute_sheet()
        self.assertEqual(batch.slip_ids.journal_id, other_journal)

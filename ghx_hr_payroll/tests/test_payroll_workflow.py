from datetime import date

from odoo import Command
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestPayrollWorkflow(TransactionCase):
    """ The payslip and batch workflows of a payroll officer: compute, confirm, refund and batch generation. """

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        rules = cls.env.ref('ghx_hr_payroll.hr_rule_basic') | cls.env.ref('ghx_hr_payroll.hr_rule_net')
        cls.structure = cls.env['hr.payroll.structure'].create({
            'name': 'Workflow Structure', 'code': 'PAYFLOW', 'parent_id': False,
            'rule_ids': [Command.set(rules.ids)],
        })
        cls.company = cls.env.company

    def _employee(self, name, wage=3000.0, company=None):
        company = company or self.company
        employee = self.env['hr.employee'].create({'name': name, 'company_id': company.id})
        self.env['hr.contract'].create({
            'name': f'{name} Contract', 'employee_id': employee.id, 'wage': wage, 'company_id': company.id,
            'struct_id': self.structure.id, 'date_start': date(2026, 1, 1), 'state': 'open',
        })
        return employee

    def _payslip(self, employee):
        payslip = self.env['hr.payslip'].create({
            'name': 'June', 'employee_id': employee.id, 'contract_id': employee.contract_id.id,
            'struct_id': self.structure.id, 'date_from': date(2026, 6, 1), 'date_to': date(2026, 6, 30),
        })
        payslip.compute_sheet()
        return payslip

    @staticmethod
    def _totals(payslip):
        return {line.code: round(line.total, 2) for line in payslip.line_ids}

    def test_compute_and_confirm(self):
        payslip = self._payslip(self._employee('Compute Employee', wage=3250.0))
        self.assertTrue(payslip.number, 'computing a payslip gives it its number')
        self.assertEqual(self._totals(payslip), {'BASIC': 3250.0, 'NET': 3250.0})
        payslip.action_payslip_done()
        self.assertEqual(payslip.state, 'done')
        self.assertEqual(self._totals(payslip)['NET'], 3250.0, 'confirming keeps the computed amounts')

    def test_refund_once_at_the_original_values(self):
        payslip = self._payslip(self._employee('Refund Employee'))
        with self.assertRaises(UserError, msg='a draft payslip cannot be refunded'):
            payslip.refund_sheet()
        payslip.action_payslip_done()
        payslip.refund_sheet()
        refund = payslip.refund_ids
        self.assertEqual(len(refund), 1)
        self.assertTrue(refund.credit_note)
        self.assertEqual(refund.state, 'done')
        self.assertEqual(self._totals(refund), self._totals(payslip))
        with self.assertRaises(UserError, msg='a payslip is refunded only once'):
            payslip.refund_sheet()
        with self.assertRaises(UserError, msg='a refund is not refunded'):
            refund.refund_sheet()

    def test_batch_generates_the_payslips_of_its_company(self):
        first, second = self._employee('Batch One', 2000.0), self._employee('Batch Two', 2500.0)
        batch = self.env['hr.payslip.run'].create({
            'name': 'June Batch', 'date_start': date(2026, 6, 1), 'date_end': date(2026, 6, 30),
        })
        self.assertEqual(batch.company_id, self.company)
        wizard = self.env['hr.payslip.employees'].create({'employee_ids': [Command.set((first | second).ids)]})
        wizard.with_context(active_id=batch.id).compute_sheet()
        self.assertEqual(batch.slip_ids.employee_id, first | second)
        self.assertEqual(sorted(batch.slip_ids.mapped(lambda slip: self._totals(slip)['NET'])), [2000.0, 2500.0])
        # generating again does not duplicate the payslips
        wizard.with_context(active_id=batch.id).compute_sheet()
        self.assertEqual(len(batch.slip_ids), 2)

    def test_batch_refuses_employees_of_another_company(self):
        other = self.env['res.company'].create({'name': 'Other Batch Company'})
        outsider = self._employee('Outsider', company=other)
        batch = self.env['hr.payslip.run'].create({
            'name': 'June Batch', 'date_start': date(2026, 6, 1), 'date_end': date(2026, 6, 30),
        })
        wizard = self.env['hr.payslip.employees'].create({'employee_ids': [Command.set(outsider.ids)]})
        with self.assertRaises(UserError):
            wizard.with_context(active_id=batch.id).compute_sheet()
        self.assertFalse(batch.slip_ids)

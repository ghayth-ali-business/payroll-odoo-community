from odoo import _, api, fields, models
from odoo.exceptions import UserError


class HrPayslip(models.Model):
    _inherit = 'hr.payslip'

    journal_id = fields.Many2one(
        'account.journal', string='Salary Journal', check_company=True,
        domain="[('type', '=', 'general')]",
        compute='_compute_journal_id', store=True, readonly=False, precompute=True)
    accounting_date = fields.Date(
        string='Accounting Date', copy=False,
        help='The date of the journal entry. Empty, the last day of the period.')
    move_id = fields.Many2one('account.move', string='Journal Entry', readonly=True, copy=False, index='btree_not_null')

    @api.depends('company_id', 'payslip_run_id')
    def _compute_journal_id(self):
        for payslip in self:
            if not payslip.journal_id or payslip.journal_id.company_id != payslip.company_id:
                payslip.journal_id = payslip.payslip_run_id.journal_id or payslip.company_id.ghx_payroll_journal_id

    def write(self, vals):
        res = super().write(vals)
        if vals.get('state') == 'done':
            # every way a payslip is confirmed: the button, a batch or a refund
            self.filtered(lambda payslip: payslip.state == 'done' and not payslip.move_id)._ghx_post_move()
        elif vals.get('state') == 'cancel':
            self._ghx_cancel_move()
        return res

    def _ghx_move_line_values(self):
        """ :return: the values of the lines of the journal entry of the payslip, balanced. The debit account of a
            rule is debited and its credit account credited with the amount of the rule; a refund the other way. """
        self.ensure_one()
        currency = self.company_id.currency_id
        partner = self.employee_id.work_contact_id
        lines = []
        for line in self.line_ids:
            amount = currency.round(abs(line.total))
            if currency.is_zero(amount):
                continue
            rule = line.salary_rule_id.with_company(self.company_id)
            for account, debit in ((rule.account_debit_id, True), (rule.account_credit_id, False)):
                if not account:
                    continue
                if self.credit_note:
                    debit = not debit
                lines.append({
                    'name': line.name,
                    'account_id': account.id,
                    'partner_id': partner.id,
                    'debit': amount if debit else 0.0,
                    'credit': 0.0 if debit else amount,
                })
        if not lines:
            return lines
        difference = currency.round(sum(line['debit'] - line['credit'] for line in lines))
        if not currency.is_zero(difference):
            account = self.journal_id.default_account_id
            if not account:
                raise UserError(_(
                    'The entry of the payslip %(payslip)s is unbalanced by %(amount)s. Set the accounts of its salary '
                    'rules, or a default account on the journal %(journal)s for the adjustment.',
                    payslip=self.number or self.name, amount=difference, journal=self.journal_id.display_name))
            lines.append({
                'name': _('Adjustment Entry'),
                'account_id': account.id,
                'partner_id': partner.id,
                'debit': -difference if difference < 0 else 0.0,
                'credit': difference if difference > 0 else 0.0,
            })
        return lines

    def _ghx_post_move(self):
        for payslip in self:
            line_values = payslip._ghx_move_line_values()
            if not line_values:
                # no account on the rules: the company does not post its payroll
                continue
            if not payslip.journal_id:
                raise UserError(_('Set the salary journal of the payslip %s, or the default one in the Payroll '
                                  'settings.', payslip.number or payslip.name))
            # a payroll officer posts the entry of the payroll without being an accountant
            move = self.env['account.move'].sudo().with_company(payslip.company_id).create({
                'move_type': 'entry',
                'journal_id': payslip.journal_id.id,
                'date': payslip.accounting_date or payslip.date_to,
                'ref': ' - '.join(filter(None, [payslip.number, payslip.name])),
                'line_ids': [fields.Command.create(values) for values in line_values],
            })
            move.action_post()
            super(HrPayslip, payslip).write({'move_id': move.id})

    def _ghx_cancel_move(self):
        for payslip in self.filtered('move_id'):
            move = payslip.move_id.sudo()
            if move.state == 'posted':
                move._reverse_moves([{'ref': _('Cancellation of %s', move.ref or move.name)}], cancel=True)
            else:
                move.unlink()
            super(HrPayslip, payslip).write({'move_id': False})

    def action_open_move(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': self.move_id.id,
        }


class HrPayslipRun(models.Model):
    _inherit = 'hr.payslip.run'

    journal_id = fields.Many2one(
        'account.journal', string='Salary Journal', check_company=True,
        domain="[('type', '=', 'general')]",
        compute='_compute_journal_id', store=True, readonly=False, precompute=True)

    @api.depends('company_id')
    def _compute_journal_id(self):
        for batch in self:
            if not batch.journal_id or batch.journal_id.company_id != batch.company_id:
                batch.journal_id = batch.company_id.ghx_payroll_journal_id

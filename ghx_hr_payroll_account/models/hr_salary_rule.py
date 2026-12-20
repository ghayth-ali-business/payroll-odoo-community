from odoo import fields, models


class HrSalaryRule(models.Model):
    _inherit = 'hr.salary.rule'

    # company dependent: a rule shared by several companies posts to the accounts of each company
    account_debit_id = fields.Many2one(
        'account.account', string='Debit Account', company_dependent=True,
        help='Debited with the amount of the rule, e.g. the salary expense.')
    account_credit_id = fields.Many2one(
        'account.account', string='Credit Account', company_dependent=True,
        help='Credited with the amount of the rule, e.g. the salaries payable for the net, or the tax payable '
             'for a deduction.')

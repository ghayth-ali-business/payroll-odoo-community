from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    ghx_payroll_journal_id = fields.Many2one(
        'account.journal', string='Salary Journal', check_company=True,
        domain="[('type', '=', 'general')]",
        help='The journal of the entries of the confirmed payslips.')


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    ghx_payroll_journal_id = fields.Many2one(related='company_id.ghx_payroll_journal_id', readonly=False)

from odoo import fields, models

# Defaults as published in 2026 (Income Tax Law 24 of 2003 as amended, Legislative Decree 24 of 2020,
# Decree 67 of 2026 for the minimum wage exempted from the tax), amounts in new Syrian pounds. They are
# settings: the company checks them with its accountant and updates them when the law changes.


class ResCompany(models.Model):
    _inherit = 'res.company'

    ghx_sy_si_employee_rate = fields.Float(
        string='Employee Social Insurance (%)', default=7.0, digits='Payroll Rate',
        help='Deducted from the basic salary of the employee, before the salary tax.')
    ghx_sy_si_employer_rate = fields.Float(
        string='Employer Social Insurance (%)', default=17.0, digits='Payroll Rate',
        help='Paid by the company on the basic salary, on top of the salary.')
    ghx_sy_si_ceiling = fields.Float(
        string='Insured Wage Ceiling', digits='Payroll',
        help='The highest monthly basic salary the social insurance applies to. Zero: no ceiling.')
    ghx_sy_tax_exemption = fields.Float(
        string='Monthly Tax Exemption', default=12560.0, digits='Payroll',
        help='The part of the monthly salary free of the salary tax (the minimum wage), in the company currency.')
    ghx_sy_tax_rate = fields.Float(
        string='Salary Tax (%)', default=15.0, digits='Payroll Rate',
        help='The rate of the salary tax on the monthly taxable salary.')


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    ghx_sy_si_employee_rate = fields.Float(related='company_id.ghx_sy_si_employee_rate', readonly=False)
    ghx_sy_si_employer_rate = fields.Float(related='company_id.ghx_sy_si_employer_rate', readonly=False)
    ghx_sy_si_ceiling = fields.Float(related='company_id.ghx_sy_si_ceiling', readonly=False)
    ghx_sy_tax_exemption = fields.Float(related='company_id.ghx_sy_tax_exemption', readonly=False)
    ghx_sy_tax_rate = fields.Float(related='company_id.ghx_sy_tax_rate', readonly=False)

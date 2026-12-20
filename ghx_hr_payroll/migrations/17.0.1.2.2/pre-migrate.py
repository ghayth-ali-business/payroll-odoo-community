from odoo import SUPERUSER_ID, Command, api


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    template = env.ref('base.default_user', raise_if_not_found=False)
    manager = env.ref('ghx_hr_payroll.group_hr_payroll_manager', raise_if_not_found=False)
    if template and manager:
        template.write({'groups_id': [Command.unlink(manager.id)]})

    env['ir.model.data'].search([
        ('module', '=', 'ghx_hr_payroll'),
        ('name', '=', 'hr_payroll_rule_officer'),
    ]).write({'noupdate': False})

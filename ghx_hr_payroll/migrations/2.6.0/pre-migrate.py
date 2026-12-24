from odoo.tools import sql


def migrate(cr, version):
    """ The amounts of the salary components of the contracts get a currency of their own. Those already entered are
        what the payslips paid until now: amounts in the currency of the company, whatever the one of the component. """
    if sql.column_exists(cr, 'hr_version_salary_component', 'currency_id'):
        return
    sql.create_column(cr, 'hr_version_salary_component', 'currency_id', 'int4')
    cr.execute("""
        UPDATE hr_version_salary_component line
           SET currency_id = company.currency_id
          FROM hr_version version
          JOIN res_company company ON company.id = version.company_id
         WHERE version.id = line.version_id
    """)

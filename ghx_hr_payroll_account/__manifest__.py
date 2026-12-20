{
    'name': 'HEXolution Payroll Accounting',
    'author': 'HEXolution DX',
    'maintainer': 'HEXolution DX',
    'website': 'https://hex-solution.com/',
    'support': 'support@hex-solution.com',
    'category': 'Human Resources/Payroll',
    'version': '20.0.1.0.0',
    'summary': 'Post confirmed payslips as journal entries, for any country and chart of accounts',
    'description': """
Each salary rule names the account it debits and the account it credits, per company. Confirming a payslip
posts its journal entry in the salary journal; a refund posts the opposite entry and cancelling a confirmed
payslip reverses its entry.
""",
    'depends': ['ghx_hr_payroll', 'account'],
    'data': [
        'views/hr_salary_rule_views.xml',
        'views/hr_payslip_views.xml',
        'views/res_config_settings_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
}

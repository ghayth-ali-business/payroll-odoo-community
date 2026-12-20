{
    'name': 'HEXolution Payroll - Syria',
    'author': 'HEXolution DX',
    'maintainer': 'HEXolution DX',
    'website': 'https://hex-solution.com/',
    'support': 'support@hex-solution.com',
    'category': 'Human Resources/Payroll',
    'version': '17.0.1.0.0',
    'summary': 'Syrian salary structure: social insurance and salary tax, with rates editable per company',
    'description': """
A salary structure for Syria: employee and employer social insurance on the basic salary, up to an optional
insured wage ceiling, and the salary tax on the gross after the employee insurance and the monthly exemption.
The rates, the ceiling and the exemption are company settings, so a change of law needs no new version.
Check them with the company's accountant before the first payroll.
""",
    'depends': ['ghx_hr_payroll'],
    'data': [
        'data/hr_payroll_sy_data.xml',
        'views/res_config_settings_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
}

{
    'name': 'HEXolution HR Base',
    'version': '20.0.1.0.6',
    'category': 'Human Resources/Payroll',
    'summary': 'Shared foundation for GHX Payroll: the My HR menu and the employee category of the contract',
    'maintainer': 'HEXolution DX',
    'website': 'https://hex-solution.com/',
    'support': 'support@hex-solution.com',
    'author': 'HEXolution DX',
    'license': 'LGPL-3',
    'depends': ['hr'],
    'data': [
        'views/hr_version_views.xml',
        'views/menu.xml',
    ],
    'pre_init_hook': 'pre_init_hook',
}

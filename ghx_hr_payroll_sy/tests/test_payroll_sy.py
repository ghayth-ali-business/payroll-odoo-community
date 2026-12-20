from datetime import date

from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestPayrollSyria(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.company.write({
            'ghx_sy_si_employee_rate': 7.0, 'ghx_sy_si_employer_rate': 17.0, 'ghx_sy_si_ceiling': 0.0,
            'ghx_sy_tax_exemption': 12560.0, 'ghx_sy_tax_rate': 15.0,
        })
        cls.structure = cls.env.ref('ghx_hr_payroll_sy.structure_sy')

    def _payslip(self, wage):
        employee = self.env['hr.employee'].create({'name': 'Damascus Employee', 'company_id': self.company.id})
        contract = self.env['hr.contract'].create({
            'name': 'Damascus Contract', 'employee_id': employee.id, 'wage': wage, 'company_id': self.company.id,
            'struct_id': self.structure.id, 'date_start': date(2026, 1, 1), 'state': 'open',
        })
        payslip = self.env['hr.payslip'].create({
            'name': 'June', 'employee_id': employee.id, 'contract_id': contract.id,
            'struct_id': self.structure.id, 'date_from': date(2026, 6, 1), 'date_to': date(2026, 6, 30),
        })
        payslip.compute_sheet()
        return {line.code: round(line.total, 2) for line in payslip.line_ids}

    def test_the_published_example(self):
        """ 100,000 a month: 7,000 insurance, 80,440 taxable after the 12,560 exemption, 12,066 tax. """
        totals = self._payslip(100000.0)
        self.assertEqual(totals['SYSIEE'], -7000.0)
        self.assertEqual(totals['SYTAX'], -12066.0)
        self.assertEqual(totals['NET'], 80934.0)
        self.assertEqual(totals['SYSIER'], 17000.0, 'the employer insurance is a company cost')

    def test_no_tax_under_the_exemption(self):
        totals = self._payslip(12000.0)
        self.assertEqual(totals['SYTAX'], 0.0)
        self.assertEqual(totals['NET'], 12000.0 - 840.0)

    def test_the_settings_drive_the_amounts(self):
        """ A change of law is a change of settings: a ceiling and new rates. """
        self.company.write({'ghx_sy_si_ceiling': 50000.0, 'ghx_sy_tax_rate': 10.0, 'ghx_sy_tax_exemption': 0.0})
        totals = self._payslip(100000.0)
        self.assertEqual(totals['SYSIEE'], -3500.0, 'insurance on the ceiling only')
        self.assertEqual(totals['SYSIER'], 8500.0)
        self.assertEqual(totals['SYTAX'], -9650.0)

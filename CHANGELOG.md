# GHX Payroll changelog

## Unreleased

- Salary components in another currency: an amount on a contract keeps the currency of its component, and each payslip pays it at the exchange rate of the last day of its period. A missing rate stops the payslip with a message. Amounts already on the contracts stay in the company currency.
- Custom salary rules that sum `line.amount` over `contract.salary_component_ids` should read `line.get_amount(payslip.date_to)`. Rules reading `components.<CODE>` need no change.

## 1.1.0 (2026-12-20)

- Added HEXolution Payroll Accounting (`ghx_hr_payroll_account`): debit and credit accounts per salary rule and company, a salary journal per company, payslip and batch. Confirming a payslip posts its entry, a refund posts the opposite entry and cancelling reverses it.
- Added HEXolution Payroll - Syria (`ghx_hr_payroll_sy`), optional: employee and employer social insurance with an optional insured wage ceiling, and the salary tax after the monthly exemption. Rates and amounts are company settings.
- Arabic translations for both new modules.

## 1.0.0 (2026-12-20)

- Prepared the GHX adaptation of the upstream payroll and HR base modules for Odoo 20 Community.

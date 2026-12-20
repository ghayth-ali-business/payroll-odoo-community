# GHX Payroll changelog

## 1.1.0 (2026-12-20)

- Added HEXolution Payroll Accounting (`ghx_hr_payroll_account`): debit and credit accounts per salary rule and company, a salary journal per company, payslip and batch. Confirming a payslip posts its entry, a refund posts the opposite entry and cancelling reverses it.
- Added HEXolution Payroll - Syria (`ghx_hr_payroll_sy`), optional: employee and employer social insurance with an optional insured wage ceiling, and the salary tax after the monthly exemption. Rates and amounts are company settings.
- Arabic translations for both new modules.

## 1.0.0 (2026-12-20)

- Added company restrictions for payslips, payroll detail records and payroll analysis.
- Restricted officers to their own and their departmental subordinates' payslip records.
- Removed the default Payroll Manager grant for new users and added an upgrade step for the user template.
- Added a synthetic regression for the default role and company boundaries.
- Isolated payroll batches by company and migrated batches with unambiguous ownership.
- Limited worked days to contract dates and calculated each included contract with its own salary structure and inputs.
- Refunded confirmed payslip lines at their original values and prevented repeated refunds of the same linked payslip.

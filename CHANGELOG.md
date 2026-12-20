# GHX Payroll changelog

## Unreleased

- Added company restrictions for payslips, payroll detail records and payroll analysis.
- Restricted officers to their own and their departmental subordinates' payslip records.
- Removed the default Payroll Manager grant for new users and added an upgrade step for the user template.
- Added a synthetic regression for the default role and company boundaries.
- Isolated payroll batches by company and migrated batches with unambiguous ownership.
- Limited worked days to contract dates and calculated each included contract with its own salary structure and inputs.
- Refunded confirmed payslip lines at their original values and prevented repeated refunds of the same linked payslip.

# GHX Payroll for Odoo 17 Community

Maintained by HEXolution DX. An adapted distribution of Odoo Mates payroll code with original attribution in [ATTRIBUTION.md](ATTRIBUTION.md) and [NOTICE](NOTICE).

## Installation

This branch is for Odoo 17 Community. Dependencies are Community Mail, Employees, Contracts and Time Off.
Add the repository root to the Odoo addons path, restart Odoo, update the Apps list and install **HEXolution Payroll** (`ghx_hr_payroll`). Odoo resolves the declared addon dependencies.

## Configuration and workflows

Assign Payroll Officer and Payroll Manager groups to authorized staff. Configure employee contracts and assign an eligible salary structure.
Set up salary categories, rules and structures before computing payslips. Review worked days, inputs and totals before confirming individual slips or a batch.
Validate the rules against your own independently calculated payroll examples.

## Upgrade

Back up the database and filestore, deploy this branch to a disposable copy and update `ghx_hr_payroll` using Odoo's normal module upgrade workflow.
Confirm representative balances, employee permissions, batch workflows and report output before applying the upgrade to a live system.

On an upgrade from 17.0.1.2.1, review individual Payroll Manager assignments. The upgrade removes the manager group from the default user template but preserves existing individual assignments. Allow only authorized employees to keep that group.

The upgrade assigns existing batches to a company when the payslips or the automatic batch marker determine ownership without conflict. Batches with no reliable company are kept and hidden from ordinary payroll access. A system administrator must review those batches and resolve conflicting payslip companies before assigning ownership. Existing refunds and their amounts remain unchanged. Review legacy unlinked credit notes before reissuing refunds.

## Limitations

This package provides generic payroll. Country-specific tax rules, statutory deductions and statutory filings require separate localization and validation.
Automatic payroll journal posting is outside the bundled modules.
Worked days are limited to the contract dates. Configure salary rules to apply the appropriate proration and unpaid leave policy to amounts.

## Security

Report suspected security issues privately to support@hex-solution.com. Include the Odoo version and addon revision. Omit real payroll and personal data.

The add-ons are distributed under LGPL-3 (see [licenses/LGPL-3.txt](licenses/LGPL-3.txt)). The [MIT notice](LICENSE) covers original GHX repository material. See [NOTICE](NOTICE) and [ATTRIBUTION.md](ATTRIBUTION.md) for upstream credits.

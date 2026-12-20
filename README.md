# GHX Payroll for Odoo 20 Community

Maintained by HEXolution DX. An adapted distribution of Odoo Mates payroll code with original attribution in [ATTRIBUTION.md](ATTRIBUTION.md) and [NOTICE](NOTICE).

## Installation

This branch is for Odoo 20 Community. Dependencies are Community Mail and Time Off, plus the bundled GHX HR Base addon (which depends on Employees).
Add the repository root to the Odoo addons path, restart Odoo, update the Apps list and install **HEXolution Payroll** (`ghx_hr_payroll`). Odoo resolves the declared addon dependencies.

## Configuration and workflows

Assign Payroll Officer and Payroll Manager groups to authorized staff. Configure employee versions and salary structures. GHX Payroll also supports components, parameters, brackets, variance, retro pay and employee self-service for confirmed payslips.
Set up salary categories, rules and structures before computing payslips. Review worked days, inputs and totals before confirming individual slips or a batch.
Validate the rules against your own independently calculated payroll examples.

## Upgrade

Back up the database and filestore, deploy this branch to a disposable copy and update `ghx_hr_payroll` using Odoo's normal module upgrade workflow.
Confirm representative balances, employee permissions, batch workflows and report output before applying the upgrade to a live system.

## Limitations

This package provides generic payroll. Country-specific tax rules, statutory deductions and statutory filings require separate localization and validation.
Automatic payroll journal posting is outside the bundled modules.

## Security

Report suspected security issues privately to support@hex-solution.com. Include the Odoo version and addon revision. Omit real payroll and personal data.

The add-ons are distributed under LGPL-3 (see [licenses/LGPL-3.txt](licenses/LGPL-3.txt)). The [MIT notice](LICENSE) covers original GHX repository material. See [NOTICE](NOTICE) and [ATTRIBUTION.md](ATTRIBUTION.md) for upstream credits.

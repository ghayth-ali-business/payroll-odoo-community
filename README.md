# GHX Payroll for Odoo 17 Community

Maintained by HEXolution DX. An adapted distribution of Odoo Mates payroll code with original attribution in [ATTRIBUTION.md](ATTRIBUTION.md) and [NOTICE](NOTICE).

## Installation

This branch is for Odoo 17 Community. Dependencies are Community Mail, Employees, Contracts and Time Off.
Add the repository root to the Odoo addons path, restart Odoo, update the Apps list and install **HEXolution Payroll** (`ghx_hr_payroll`). Odoo resolves the declared addon dependencies.

## Configuration and workflows

Assign Payroll Officer and Payroll Manager groups to authorized staff. Configure employee contracts and assign an eligible salary structure.
Set up salary categories, rules and structures before computing payslips. Review worked days, inputs and totals before confirming individual slips or a batch.
Validate the rules against your own independently calculated payroll examples.

## Payroll accounting and country rules

Install **HEXolution Payroll Accounting** (`ghx_hr_payroll_account`) to post payslips: set the salary journal in the Payroll settings and the debit and credit accounts on each salary rule (Accounting tab). A rule's debit account is debited and its credit account credited with the rule amount; a refund posts the opposite entry and cancelling a confirmed payslip reverses its entry. Rules without accounts are not posted, and an unbalanced entry goes to the journal's default account.

The base payroll is country neutral. For Syria, install **HEXolution Payroll - Syria** (`ghx_hr_payroll_sy`) and use the **Syria: Employees** structure. Its social insurance rates, insured wage ceiling, salary tax rate and monthly exemption are Payroll settings per company, set by default to the rates published in 2026. Check them with the company's accountant before the first payroll. Other countries add their rules to a structure of their own in the same way.

## Upgrade

Back up the database and filestore, deploy this branch to a disposable copy and update `ghx_hr_payroll` using Odoo's normal module upgrade workflow.
Confirm representative balances, employee permissions, batch workflows and report output before applying the upgrade to a live system.

On an upgrade from 17.0.1.2.1, review individual Payroll Manager assignments. The upgrade removes the manager group from the default user template but preserves existing individual assignments. Allow only authorized employees to keep that group.

The upgrade assigns existing batches to a company when the payslips or the automatic batch marker determine ownership without conflict. Batches with no reliable company are kept and hidden from ordinary payroll access. A system administrator must review those batches and resolve conflicting payslip companies before assigning ownership. Existing refunds and their amounts remain unchanged. Review legacy unlinked credit notes before reissuing refunds.

## Limitations

The base payroll is generic. The Syria module covers social insurance and the salary tax; statutory filings and other countries need their own rules and validation.
Worked days are limited to the contract dates. Configure salary rules to apply the appropriate proration and unpaid leave policy to amounts.

## Security

Report suspected security issues privately to support@hex-solution.com. Include the Odoo version and addon revision. Omit real payroll and personal data.

The add-ons are distributed under LGPL-3 (see [licenses/LGPL-3.txt](licenses/LGPL-3.txt)). The [MIT notice](LICENSE) covers original GHX repository material. See [NOTICE](NOTICE) and [ATTRIBUTION.md](ATTRIBUTION.md) for upstream credits.

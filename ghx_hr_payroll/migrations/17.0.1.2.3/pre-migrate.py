def migrate(cr, version):
    cr.execute("ALTER TABLE hr_payslip_run ADD COLUMN IF NOT EXISTS company_id integer")
    # Assign only batches with unambiguous ownership. Preserve every existing link and record.
    cr.execute("""
        UPDATE hr_payslip_run AS batch
           SET company_id = slips.company_id
          FROM (
                SELECT payslip_run_id, MIN(company_id) AS company_id
                  FROM hr_payslip
                 WHERE payslip_run_id IS NOT NULL
                 GROUP BY payslip_run_id
                HAVING COUNT(*) = COUNT(company_id) AND COUNT(DISTINCT company_id) = 1
               ) AS slips
         WHERE batch.id = slips.payslip_run_id
           AND batch.company_id IS NULL
           AND (batch.om_monthly_company_id IS NULL OR batch.om_monthly_company_id = slips.company_id)
    """)
    cr.execute("""
        UPDATE hr_payslip_run AS batch
           SET company_id = batch.om_monthly_company_id
         WHERE batch.company_id IS NULL
           AND batch.om_monthly_company_id IS NOT NULL
           AND NOT EXISTS (SELECT 1 FROM hr_payslip WHERE payslip_run_id = batch.id)
    """)

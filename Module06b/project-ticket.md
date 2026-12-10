# Module 6b project ticket · Calibration queue

This was my candidate at the end of Module 6b. Our final team selected RheinWerk Components and assigned me its normalized-records and reporting-copy section. [Actual team project](../Module07/README.md)

| Ticket item | Original proposal |
|---|---|
| Person | Anke Reuter, a fictional maintenance-data coordinator in Gütersloh |
| Decision | Which active machines should the technician check before the next shift? |
| First query | For one site, list active machines already overdue or due within 30 days, earliest deadline first. |
| Data | Reproducibly generated machine and site records with vendor-specific calibration metadata. |

In the proposed schema, `device` would have a site foreign key, an active flag and validated ISO-date metadata. With a bound site ID and inclusive cutoff date, the first query would be:

```sql
SELECT name, json_extract(meta, '$.calibration_due') AS due
FROM device
WHERE site_id = ? AND active = 1
  AND json_extract(meta, '$.calibration_due') <= ?
ORDER BY due, name;
```

A missing deadline is unknown and needs a separate data-quality check. The Module 6b JSON lab uses a smaller demonstration schema. [Module 6b task](README.md)

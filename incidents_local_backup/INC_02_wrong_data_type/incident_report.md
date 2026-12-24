# INC_02_wrong_data_type

- **Summary:** Non-numeric quantity or unit_price in raw CSV
- **Status:** Resolved
- **Root Cause:** Input data or environment variance caught during ETL validation/loading.
- **Resolution:** Enforced schema validation, quarantine routing, idempotent MySQL upserts/inserts, and structured run logging.
- **Prevention:** Automated pre-load checks, `config.example.json`, and reconciliation queries.

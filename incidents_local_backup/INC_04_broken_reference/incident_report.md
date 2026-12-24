# INC_04_broken_reference

- **Summary:** Customer, product, or store ID missing from master tables
- **Status:** Resolved
- **Root Cause:** Input data or environment variance caught during ETL validation/loading.
- **Resolution:** Enforced schema validation, quarantine routing, idempotent MySQL upserts/inserts, and structured run logging.
- **Prevention:** Automated pre-load checks, `config.example.json`, and reconciliation queries.

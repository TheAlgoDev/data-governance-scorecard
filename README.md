# data-governance-scorecard

Measure ownership, freshness and field completeness in [CSV](assets.csv) or a SQLite `assets` table. Supply an owner column named `owner` and an `updated` date in YYYY-MM-DD format.

The sample has one owner and one fresh record across two rows. Five of eight fields are populated (62.5%, rounded to 62% using Python's nearest-even rule). Fresh records are zero to 30 days old on the supplied date. Future dates fail freshness.

The review list flags exact column names email, phone and ssn regardless of case. It cannot detect personal information in values. Use small trusted datasets as rows are loaded into memory.

## Try the example

Use Python 3.12 in a fresh virtual environment from the repository root.

```sh
python app.py assets.csv 2026-01-15
python -m unittest -v
```

## Related work

[graph-architecture-decisions](https://github.com/TheAlgoDev/graph-architecture-decisions) · [Thompson Axiomata LLC](https://thompsonaxiomata.com/)

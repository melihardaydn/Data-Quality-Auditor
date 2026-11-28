# Data Quality Auditor

CSV profiling for missing values and duplicate records.

## Status
Educational prototype developed with AI assistance. Not a production system. Examples use synthetic data.

## Usage
Python 3.10+; no external dependencies.

```bash
python app.py sample.csv
python -m unittest -v
```

## Limitations
In-memory processing; exact duplicates only, no schema type inference.

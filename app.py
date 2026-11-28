import csv
import json
import sys

def audit(rows, columns):
    missing = {c:sum(not str(row.get(c) or '').strip() for row in rows) for c in columns}
    unique = {tuple(row.get(c) for c in columns) for row in rows}
    return {'rows':len(rows),'missing':missing,'duplicates':len(rows)-len(unique)}

def audit_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError('Missing or duplicate headers')
        rows = list(reader)
        if any(None in row for row in rows): raise ValueError('Unexpected extra fields')
        return audit(rows,reader.fieldnames)

if __name__ == '__main__':
    print(json.dumps(audit_csv(sys.argv[1]), indent=2))

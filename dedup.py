import csv
import re
import sys


def normalize_key(value: str) -> str:
    cleaned = value.strip().lower()
    cleaned = re.sub(r"[-_]+", " ", cleaned)
    cleaned = re.sub(r"[^\w\s]", "", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def find_duplicates(csv_path: str, key_col: str) -> dict:
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    seen = {}
    dups = []
    for row in rows:
        raw = row.get(key_col, "")
        norm = normalize_key(raw)
        if norm in seen:
            dups.append({"key": norm, "first": seen[norm], "dup": raw})
        else:
            seen[norm] = raw

    return {
        "total_rows": len(rows),
        "unique_keys": len(seen),
        "duplicates": dups,
    }


def main():
    if len(sys.argv) != 3:
        print("Usage: python dedup.py data.csv kolom_kunci")
        sys.exit(1)
    res = find_duplicates(sys.argv[1], sys.argv[2])
    print(f"Rows: {res['total_rows']} | Unique: {res['unique_keys']} | Dups: {len(res['duplicates'])}")


if __name__ == "__main__":
    main()

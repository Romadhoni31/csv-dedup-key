import csv
import re
import sys


def normalize_key(value: str) -> str:
    cleaned = re.sub(r"\s+", " ", value.strip().lower())
    return re.sub(r"[^\w\s-]", "", cleaned)


def find_duplicates(csv_path: str, key_col: str) -> dict:
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        seen = {}
        dups = []
        total = 0
        for row in reader:
            total += 1
            raw = row.get(key_col, "")
            norm = normalize_key(raw)
            if norm in seen:
                dups.append({"key": norm, "first": seen[norm], "dup": raw})
            else:
                seen[norm] = raw
    return {"total_rows": total, "unique_keys": len(seen), "duplicates": dups}


def main():
    if len(sys.argv) != 3:
        print("Usage: python dedup.py data.csv kolom_kunci")
        sys.exit(1)
    res = find_duplicates(sys.argv[1], sys.argv[2])
    print(f"Rows: {res['total_rows']} | Unique: {res['unique_keys']} | Dups: {len(res['duplicates'])}")


if __name__ == "__main__":
    main()

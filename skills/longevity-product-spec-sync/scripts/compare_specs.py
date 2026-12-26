"""Compare complete CSV snapshots for the same scope. No writes or network calls."""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

COLUMNS = ("model", "variant", "field", "value", "unit", "status")
LENGTH = {"mm": 1, "cm": 10, "m": 1000}
DECIMAL = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]+)?|\.[0-9]+)")


def read_table(path):
    records = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        if tuple(next(rows, ())) != COLUMNS:
            raise ValueError(f"{path.name}: expected {','.join(COLUMNS)}")
        for row in rows:
            if not row:
                continue
            cells = tuple(cell.strip() for cell in row)
            if len(cells) != len(COLUMNS) or not all(cells):
                raise ValueError(f"{path.name}:{rows.line_num}: incomplete or malformed row")
            key = cells[:3]
            if key in records:
                raise ValueError(f"{path.name}:{rows.line_num}: duplicate {key}")
            value, unit, status = cells[3:]
            if unit in LENGTH and (len(value) > 100 or not DECIMAL.fullmatch(value)):
                raise ValueError(f"{path.name}:{rows.line_num}: expected a decimal length")
            records[key] = dict(value=value, unit=unit, status=status)
    if not records:
        raise ValueError(f"{path.name}: no records")
    return records


def equivalent(a, b):
    if a["unit"] in LENGTH and b["unit"] in LENGTH:
        def mm(entry):
            return Fraction(entry["value"]) * LENGTH[entry["unit"]]
        return a["status"] == b["status"] and mm(a) == mm(b)
    return a == b


def compare(reference, current):
    for key in sorted(reference.keys() | current.keys()):
        a, b = reference.get(key), current.get(key)
        if a and b and equivalent(a, b):
            continue
        kind = "extra" if a is None else "missing" if b is None else "changed"
        yield dict(zip(COLUMNS[:3], key), kind=kind, reference=a, actual=b)


def digest(path):
    h = sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            h.update(block)
    return h.digest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("current", type=Path, nargs="+")
    parser.add_argument("--frozen", type=Path, nargs=2, metavar=("BEFORE", "AFTER"),
                        action="append", default=[], help="Compare saved copies byte for byte")
    args = parser.parse_args(argv)
    try:
        ref = read_table(args.reference)
        audits = []
        for path in args.current:
            if path.samefile(args.reference):
                raise ValueError("An export must be separate from the reference")
            audits.append({"file": path.name, "differences": list(compare(ref, read_table(path)))})
        frozen = []
        for before, after in args.frozen:
            if before.samefile(after):
                raise ValueError("Use distinct files for each frozen pair")
            frozen.append({"before": before.name, "after": after.name,
                           "unchanged": digest(before) == digest(after)})
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Incomplete audit: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"reference_rows": len(ref), "exports": audits, "frozen": frozen},
                     ensure_ascii=False, indent=2))
    return int(any(a["differences"] for a in audits) or any(not f["unchanged"] for f in frozen))


if __name__ == "__main__":
    sys.exit(main())

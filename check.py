"""Compare two nested JSON translation dictionaries offline."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

TOKEN = re.compile(r"\{\{\s*([\w.]+)\s*\}\}|\{([\w.]+)\}")


def tokens(value):
    return Counter(match.groups() for match in TOKEN.finditer(value))


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key!r}")
        result[key] = value
    return result


def read(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    return data


def flatten(data, prefix=""):
    result = {}
    for key, value in data.items():
        path = prefix + "/" + key.replace("~", "~0").replace("/", "~1")
        if isinstance(value, dict):
            result.update(flatten(value, path))
        elif isinstance(value, str):
            result[path] = value
        else:
            raise ValueError(f"expected a string or object at {path}")
    return result


def compare(source, target):
    a, b = flatten(source), flatten(target)
    issues = []
    for path in sorted(a.keys() | b.keys()):
        if path not in b:
            kind = "missing"
        elif path not in a:
            kind = "extra"
        elif a[path].strip() and not b[path].strip():
            kind = "blank"
        elif tokens(a[path]) != tokens(b[path]):
            kind = "placeholder"
        else:
            continue
        issues.append({"path": path, "issue": kind})
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        issues = compare(read(args.source), read(args.target))
    except (ValueError, OSError, RecursionError) as error:
        print(error, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(issues, ensure_ascii=False))
    else:
        for item in issues:
            print(item["issue"], item["path"])
        print(f"{len(issues)} issue(s)")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())

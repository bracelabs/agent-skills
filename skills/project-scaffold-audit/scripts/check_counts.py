"""Reconcile audit row projections and proposed counts on stdin. No file I/O."""

import json
import sys
from collections import Counter

BUCKETS = {
    "Local": "local",
    "Promote": "promote",
    "Remove-Migrate": "removeMigrate",
    "Needs-decision": "needsDecision",
}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def identifier(value):
    return isinstance(value, str) and value and value == value.strip()


def recount(label, report):
    require(isinstance(report, dict) and set(report) == {
        "rows", "incorporated", "findings", "subtotal"
    }, f"{label}: expected rows, incorporated, findings and subtotal")
    rows, incorporated = report["rows"], report["incorporated"]
    require(isinstance(rows, list) and isinstance(incorporated, list),
            f"{label}: expected arrays for rows and incorporated")
    counts = Counter(dict.fromkeys(BUCKETS.values(), 0))
    counts["globalPromoteCandidates"] = 0
    counts["alreadyIncorporated"] = len(incorporated)
    ids = set()

    def register(item):
        require(identifier(item), f"{label}: invalid ID")
        require(item not in ids, f"{label}: duplicate ID {item}")
        ids.add(item)

    for item in incorporated:
        register(item)
    for index, row in enumerate(rows, 1):
        require(isinstance(row, list) and len(row) == 3,
                f"{label}: malformed row {index}")
        item, bucket, flag = row
        register(item)
        require(isinstance(bucket, str) and bucket in BUCKETS,
                f"{label}/{item}: unknown bucket")
        require(flag in ("yes", "no") and (flag == "no" or bucket == "Promote"),
                f"{label}/{item}: invalid Global Promote flag")
        counts[BUCKETS[bucket]] += 1
        counts["globalPromoteCandidates"] += flag == "yes"
    return counts


def compare(label, claimed, actual):
    require(isinstance(claimed, dict) and claimed.keys() == actual.keys(),
            f"{label}: expected keys {', '.join(actual)}")
    for key, expected in actual.items():
        value = claimed[key]
        require(type(value) is int and value == expected,
                f"{label}.{key}: expected {expected}, got {value!r}")


def check(data):
    require(isinstance(data, dict) and set(data) == {"reports", "summary"},
            "expected reports and summary")
    reports = data["reports"]
    require(isinstance(reports, dict) and reports, "expected at least one report")
    combined = Counter()
    verified = {}
    for label, report in reports.items():
        require(identifier(label), "invalid report label")
        counts = recount(label, report)
        compare(label, report["findings"], counts)
        subtotal = sum(counts[key] for key in BUCKETS.values())
        compare(label, {"subtotal": report["subtotal"]}, {"subtotal": subtotal})
        combined.update(counts)
        combined["total"] += subtotal
        verified[label] = dict(counts, subtotal=subtotal)
    compare("summary", data["summary"], combined)
    return {"reports": verified, "summary": combined}


if __name__ == "__main__":
    try:
        print(json.dumps(check(json.load(sys.stdin, object_pairs_hook=unique_object))))
    except ValueError as error:
        sys.exit(f"Audit counts unverified: {error}")

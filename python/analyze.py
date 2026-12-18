"""Report completion rates after validating and deduplicating voice trials."""
import csv
from pathlib import Path
from collections import defaultdict

trials = {}
with Path(__file__).with_name("trials.csv").open(newline="") as source:
    for row in csv.DictReader(source):
        key = row["trial"].strip()
        command = row["command"].strip().lower()
        outcome = int(row["success"])
        if not key or not command or outcome not in (0, 1):
            raise ValueError(row)
        if trials.setdefault(key, (command, outcome)) != (command, outcome):
            raise ValueError(f"Conflicting trial {key}")

groups = defaultdict(list)
for command, outcome in trials.values():
    groups[command].append(outcome)
for command, values in sorted(groups.items()):
    print(f"{command}: {sum(values)}/{len(values)} ({sum(values)/len(values):.1%})")

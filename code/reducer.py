#!/usr/bin/env python3
import sys

current_area = None
current_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    try:
        area, count = line.split("\t", 1)
        count = int(count)
    except ValueError:
        continue

    if current_area == area:
        current_count += count
    else:
        if current_area is not None:
            print(f"{current_area}\t{current_count}")
        current_area = area
        current_count = count

if current_area is not None:
    print(f"{current_area}\t{current_count}")

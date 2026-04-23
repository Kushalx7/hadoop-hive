#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

first_row = True
for row in reader:
    if first_row:
        first_row = False
        continue

    try:
        area_name = row[5].strip()
        if area_name:
            print(f"{area_name}\t1")
    except IndexError:
        continue

#!/usr/bin/env python
import sys

for line in sys.stdin:
    data = line.strip().split("\t")
    if len(data) >= 8:
        if data[0] == "Person ID":
            continue
        try:
            occupation = data[3]
            duration = float(data[4])
            quality = int(data[5])
            stress = int(data[7])
            print("%s\t%.2f,%d,%d" %
                  (occupation, duration, quality, stress))
        except ValueError:
            continue

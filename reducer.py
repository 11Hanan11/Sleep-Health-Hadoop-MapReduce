#!/usr/bin/env python
import sys

results = {}

for line in sys.stdin:
    try:
        occupation, values = line.strip().split("\t")
        duration, quality, stress = map(float, values.split(","))

        if occupation not in results:
            results[occupation] = [0, 0.0, 0.0, 0.0]

        results[occupation][0] += 1
        results[occupation][1] += duration
        results[occupation][2] += quality
        results[occupation][3] += stress

    except ValueError:
        continue

for occupation in sorted(results):
    count, duration, quality, stress = results[occupation]
    print("%s\t%d\t%.2f\t%.2f\t%.2f" %
          (occupation, count, duration/count,
           quality/count, stress/count))

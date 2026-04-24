"""
BIO Problem: Short Fuse
Given f fuses of known lengths, compute all distinct time durations that can
be measured by lighting fuses from one or both ends and combining them.
"""

f = int(input())
fuses = input().split(" ")

measurable = set()

if f == 2:
    x = int(fuses[0])
    y = int(fuses[1])

    # All combinations achievable by lighting two fuses from one or both ends
    measurable = {
        0, x, y,
        x + y,
        y + x / 2,
        x + y / 2,
        x / 2 + y / 2,
        x / 2,
        y / 2,
        y - x / 2,
        x - y / 2,
        x - y,
        y - x,
        x / 2 - y / 2,
        y / 2 - x / 2,
        y / 2 - x / 4,
        y / 4 - x / 2,
        x / 2 + y / 4,
        y / 2 + x / 4,
    }

    # Remove any negative durations — these are not physically measurable
    measurable = {t for t in measurable if t >= 0}

print(len(measurable))

import sys

input = sys.stdin.readline()

h, m = map(int, input.strip().split())

nm = (m - 45) % 60

if m - 45 < 0:
    if h == 0:
        h = 23
    else:
        h -= 1


print(h, nm, sep=" ")
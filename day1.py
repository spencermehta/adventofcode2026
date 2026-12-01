import sys
from collections import defaultdict

sys.setrecursionlimit(10**6)

file_name = sys.argv[1]
with open(file_name) as f:
    f = f.read().strip()
lines = f.split("\n")

def part_one():
    d = defaultdict(int)
    for line in lines:
        num = int(line)
        d[num]+=1

    dd = sorted(d.items(), key=lambda x: x[1], reverse=True)
    p = 1
    for x in dd[:3]:
        p = p * x[0]
    return p


def part_two():
    n = 3
    d = defaultdict(int)
    for line in lines:
        num = int(line)
        d[num]+=1

    dd = sorted(d.items(), key=lambda x: x[1], reverse=False)
    p = 1
    for x in dd[:n]:
        p = p * x[0]
    return p


print(part_one())
print(part_two())

import sys
from collections import defaultdict

sys.setrecursionlimit(10**6)

file_name = sys.argv[1]
with open(file_name) as f:
    f = f.read().strip()
lines = f.split("\n")

colours = ['r','o','y','g','b','v']

def part_one():
    line = lines[0]
    L = len(colours)
    pos = 0
    D = 0
    for c in line:
        D+=1
        pos = (pos + 1 ) % L
        while colours[pos] != c:
            pos = (pos + 1 ) % L
            D+=1
    return D


def part_two():
    line = list(lines[0])
    L = len(colours)
    pos = 0
    D = 0
    while len(line) > 0:
        #costs = {colour : ((pos-1 + i) % L)+1 for i, colour in enumerate(colours)}
        costs = {colour : ((i-(pos+1)) % L)+ 1 for i, colour in enumerate(colours)}
        print(costs, pos, colours[pos], line)
        next_colour = sorted(line, key=lambda x: costs[x], reverse=True)[0]
        D += costs[next_colour]
        pos = (pos + costs[next_colour]) % L
        print(next_colour)
        line.remove(next_colour)
    return D


#print(part_one())
print(part_two())

import os, sys
from collections import Counter

example = \
r"""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

def main():
    with open("input.txt") as f:
        payload = f.read()
    #payload = example
    #part1(payload)
    part2(payload)

def part1(payload):
    assert type(payload) is str, type(payload)
    l = payload.split()
    counter = Counter(l)
    a, b, c = counter.most_common(3)
    print(int(a[0]) * int(b[0]) * int(c[0]))

def part2(payload):
    assert type(payload) is str, type(payload)
    l = payload.split()
    counter = Counter(l)
    mc = counter.most_common()
    mc.sort(key = lambda x: x[1])
    print(mc)
    a, b, c = mc[:3]
    print(int(a[0]) * int(b[0]) * int(c[0]))



if __name__ == '__main__':
    main()

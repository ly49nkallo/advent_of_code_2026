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
    assert type(payload) is str, type(payload)
    l = payload.split()
    counter = Counter(l)
    a, b, c = counter.most_common(3)
    print(int(a[0]) * int(b[0]) * int(c[0]))





if __name__ == '__main__':
    main()

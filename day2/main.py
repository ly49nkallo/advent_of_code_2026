import os, sys
from collections import Counter

def main():
    # fn = 'example2.txt'
    fn = "input.txt"
    
    with open(fn) as f:
        payload = f.read()
    # print(part1(payload))
    print(part2(payload))


def convert(color) -> int:
    return "roygbv".index(color)

def unconvert(index) -> str:
    return "roygbv"[index]
    
def part1(payload):
    distance = 0
    c = 0 # r
    for inst in payload:
        i = convert(inst)
        if i > c:
            distance += i - c
        else:
            distance += i - c + 6
        c = i
            
    return distance
    
def part2(payload):
    counter = Counter(payload)
    best_order = ["roygbv"[0 - i % 6] for i in range(6)]
    print(best_order)
    new_program = ""
    for inst in best_order:
        new_program += (inst * counter[inst])
    return part1(new_program)
    
    
if __name__ == '__main__':
    main()
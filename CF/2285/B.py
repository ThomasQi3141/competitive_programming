import sys
from collections import defaultdict, deque, Counter
from bisect import bisect_left, bisect_right
from heapq import heappush, heappop, heapify
from math import gcd, lcm, inf, floor, ceil
from itertools import accumulate
# from functools import cache

# sys.setrecursionlimit(10 ** 6)

input = sys.stdin.readline


def int_input():
    return int(input())


def string_input():
    return input().strip()


def strings_input():
    return input().split()


def map_input():
    return map(int, input().split())


def list_input():
    return list(map(int, input().split()))


def solve():
    n, k = list_input()
    s = string_input()
    # 1111
    # 1 + 4 + 3 + 2 + 1
    # 1001
    # 100
    # do we maximize diversity by maximizing the longest run? 
    # run of len n produces: sum(1 to n) + 1 diversity! -> RUNS DONT MATTER, JUST THE COUNT! 
    # 1111101
    # if we're setting to 0, the 0s dont matter
    # if we're setting to 1, the 1s dont matter! 
    # -> maximize sum(1 to n) + 1 for 1s + sum(1 to n) + 1 for 0s
    # -> flip the majority element? then tally up?
    cnt = Counter(s)
    if cnt['0'] > cnt['1']:
        elements_flipped = min(cnt['1'], k)
        cnt['1'] -= elements_flipped
        cnt['0'] += elements_flipped
    else:
        elements_flipped = min(cnt['0'], k)
        cnt['0'] -= elements_flipped
        cnt['1'] += elements_flipped
    # sum of 1 to n
    def count_sum(x):
        return x * (1 + x) // 2
    # one_count + zero_count + 1 (no flip) -> total
    print(count_sum(cnt['0']) + count_sum(cnt['1']) + 1)
    return

if __name__ == "__main__":
    t = 1
    t = int_input()  # REMEMBER TO COMMENT OUT IF NOT NEEDED
    for _ in range(t):
        solve()
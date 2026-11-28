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
    # pretty sure only 1, 2, 3 doesn't work, everything else just put 4 first, then everything else
    n = int_input()
    if n <= 3:
        print(-1)
        return
    # need to put 4 in 1 spot, then 1 in 4 spot
    result = ["4"] + ["3", "2"] + ["1"] + [str(x) for x in range(5, n + 1)]
    print(" ".join(result))
    return


if __name__ == "__main__":
    t = 1
    t = int_input()  # REMEMBER TO COMMENT OUT IF NOT NEEDED
    for _ in range(t):
        solve()
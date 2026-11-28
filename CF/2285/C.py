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
    # has to be positive
    # sort by increasing -> last duplicate = GUARANTEEED STOP, cant do anything after! 
    # -> for each max, can choose 1 <= x <= x - 1
    _ = int_input()
    arr = list_input()
    arr.sort(reverse=True)
    # we then continuously count! -> keep going until we see a duplicate
    # count in terms of "buckets" of arrays
    # bucket k = a[1..k] all changed, rest unchanged, until we hit duplicate
    # a[1..k] can be [1, a[k] - 1] for all of the elements
    # -> each time, its (a[k] - 1) * k
    # NOTE: pow(base, exp, MOD) can take in a mod!!
    MOD = 10 ** 9 + 7
    count = 1 # -> everything unchanged
    # 7 6 2 2
    for i in range(len(arr)):
        if i + 1 < len(arr) and arr[i] == arr[i + 1]:
            # hit duplicate
            break
        count += pow(arr[i] - 1, i + 1, MOD)
        count %= MOD
    print(count)

if __name__ == "__main__":
    t = 1
    t = int_input()  # REMEMBER TO COMMENT OUT IF NOT NEEDED
    for _ in range(t):
        solve()
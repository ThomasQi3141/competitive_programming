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


MOD = 10 ** 9 + 7
N = 2 * 10 ** 5 + 1
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD

inv = [1] * (N + 1)
# a^p-2
inv[N] = pow(fact[N], MOD - 2, MOD)

for i in range(N, 0, -1): 
    inv[i - 1] = inv[i] * i % MOD

def C(a, b):
    if b < 0 or b > a:
        return 0
    return fact[a] * inv[b] % MOD * inv[a - b] % MOD

def solve():
    # a[i] -> Reversed is a[n - 1 - i]
    # a[0:p1], a[p1:p2]...
    # take a[::-1] - a -> just need a bunch of partitions to = 0
    # 3 1 4 5 1 7 2 3
    # 3 2 7 1 5 4 1 3
    # 0 -1 -3 4 -4 3 1 0
    _, m, q = list_input()
    arr = list_input()
    # q:  arr[i] += v
    # diff[i] = arr[i] - arr[n - i - 1]
    # -> prefix[i] = sum(diff[..i])
    # -> when diff[i] == 0, that's a valid cut! -> # cuts CHOOSE m partitions!
    diff = [x - y for x, y in zip(arr, arr[::-1])]
    # NOTE (future): initial = 0 -> 0 in the first place
    prefix = list(accumulate(diff))[:-1] # cut last zero, not a valid cut
    # what does one update mean?
    # arr[i] += v -> diff[i] += v
    # diff[n - i - 1] = arr[n - i - 1] - arr[i]
    # -> diff[n - i - 1] -= v
    # -> prefix[i..n-i-2] += v
    # -> after each update, = # of cuts = -v in [L, R] and 0 in other places
    # -> to find the # cuts in [L, R], keep a sorted list of indices for each value, then run binary search
    value_to_positions = defaultdict(list)
    for i, n in enumerate(prefix):
        value_to_positions[n].append(i)
    # total number of 0s
    total_zeros = len(value_to_positions[0])
    # how many j in [L, R] that have prefix[j] == value
    def find_count(L, R, value):
        lst = value_to_positions[value]
        if R < L or not lst:
            return 0
        return bisect_right(lst, R) - bisect_left(lst, L)
    # print(prefix)
    # -> total # of 0s - 0s in [L, R] + -v in [L, R]
    res = []
    for _ in range(q):
        i, v = list_input()
        i -= 1 # 1-index to 0-index
        mirror = len(arr) - i - 1
        L, R = min(i, mirror), max(i, mirror)
        R -= 1
        # dependent on if i < mirror, the delta might not be set properly
        delta = -v if i < mirror else v
        cnt = total_zeros - find_count(L, R, 0) + find_count(L, R, delta)
        # -> partition into m parts = cut at m-1 places
        res.append(str(C(cnt, m - 1)))
    print('\n'.join(res))

if __name__ == "__main__":
    t = 1
    t = int_input()  # REMEMBER TO COMMENT OUT IF NOT NEEDED
    for _ in range(t):
        solve()
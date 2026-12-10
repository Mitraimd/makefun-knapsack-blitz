#!/usr/bin/env python3
"""0/1 Knapsack Blitz: Fastest Solver Wins — make.fun entry.

Exact 0/1 knapsack solver, Python 3.13, standard library only, no network.

Input (stdin): T test cases. For each case a line with N and W, then N lines
of weight and value. Output (stdout): one line per case with the maximum
achievable total value within capacity W.

Method per case (all exact):
  * everything fits -> sum of values
  * N <= 34 -> meet-in-the-middle with Pareto pruning
  * else capacity DP when W is the smaller dimension, value DP when the
    total value is smaller, otherwise a sparse Pareto-frontier DP
  * zero-weight / zero-value items are dropped first (they can never help
    an exact optimum except a zero-weight positive-value item, which is
    always taken — handled by the everything-fits / DP paths via w > 0
    filtering only for w == 0, v > 0 items: those are summed separately)
Fast I/O: the whole input is read and split once.
"""

import sys


def solve_capacity_dp(items, W):
    # Classic 0/1 DP over capacity, one row, descending capacity.
    dp = [0] * (W + 1)
    for w, v in items:
        if w > W:
            continue
        for c in range(W, w - 1, -1):
            nv = dp[c - w] + v
            if nv > dp[c]:
                dp[c] = nv
    return dp[W]


def solve_value_dp(items, W, total_v):
    # DP over value: min weight to reach each value; answer is the largest
    # value whose min weight fits. Good when the total value is small.
    INF = 10 ** 30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        for val in range(total_v, v - 1, -1):
            nw = dp[val - v] + w
            if nw < dp[val]:
                dp[val] = nw
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def pareto_frontier(items, W):
    # Sparse frontier of (weight, value) pairs, pruned to non-dominated ones.
    frontier = [(0, 0)]
    for w, v in items:
        merged = frontier + [(fw + w, fv + v) for fw, fv in frontier if fw + w <= W]
        merged.sort()
        pruned = []
        best_v = -1
        for fw, fv in merged:
            if fv > best_v:
                pruned.append((fw, fv))
                best_v = fv
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_mitm(items, W):
    # Meet in the middle: split, enumerate both halves, keep Pareto-optimal
    # subsets of the second half, binary-search the best partner for each
    # subset of the first half.
    n = len(items)
    half = n // 2
    left, right = items[:half], items[half:]

    def subsets(part):
        out = [(0, 0)]
        for w, v in part:
            out += [(sw + w, sv + v) for sw, sv in out if sw + w <= W]
        return out

    r = subsets(right)
    r.sort()
    rw, rv = [], []
    best = -1
    for w, v in r:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v

    import bisect

    ans = 0
    for w, v in subsets(left):
        if w > W:
            continue
        i = bisect.bisect_right(rw, W - w) - 1
        if i >= 0 and v + rv[i] > ans:
            ans = v + rv[i]
    return ans


def solve_case(items, W):
    # Zero-weight, positive-value items are always taken: bank them first.
    free = sum(v for w, v in items if w == 0 and v > 0)
    items = [(w, v) for w, v in items if 0 < w <= W and v > 0]
    if not items:
        return free
    total_w = sum(w for w, _ in items)
    if total_w <= W:
        return free + sum(v for _, v in items)
    total_v = sum(v for _, v in items)
    n = len(items)
    if n <= 34:
        return free + solve_mitm(items, W)
    cost_cap = n * (W + 1)
    cost_val = n * (total_v + 1)
    if cost_cap <= cost_val and cost_cap <= 20_000_000:
        return free + solve_capacity_dp(items, W)
    if cost_val < cost_cap and cost_val <= 20_000_000:
        return free + solve_value_dp(items, W, total_v)
    return free + pareto_frontier(items, W)


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    t = data[0]
    idx = 1
    out = []
    for _ in range(t):
        n, W = data[idx], data[idx + 1]
        idx += 2
        items = []
        for _ in range(n):
            items.append((data[idx], data[idx + 1]))
            idx += 2
        out.append(str(solve_case(items, W)))
    sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()

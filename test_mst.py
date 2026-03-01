import os
import sys
import random

sys.path.insert(0, 'hw1')
from main import prim_mst


def run_test(name, matrix):
    n = len(matrix)
    edges, weight = prim_mst(matrix)
    edge_count = len(edges)
    expected_edges = max(n - 1, 0)

    status = 'PASS' if edge_count == expected_edges else 'FAIL'
    print(f'{status} | {name}: n={n}, edges={edge_count}/{expected_edges}, weight={weight}')

    # Verify weight sum matches
    recount = sum(w for _, _, w in edges)
    if recount != weight:
        print(f'  FAIL: weight mismatch! sum={recount}, reported={weight}')
        status = 'FAIL'

    # Verify all edges exist in original matrix
    for u, v, w in edges:
        if matrix[u][v] != w:
            print(f'  FAIL: edge ({u},{v}) weight {w} != matrix value {matrix[u][v]}')
            status = 'FAIL'

    # Verify tree connectivity (all vertices reachable)
    if n > 1:
        adj_list = {i: [] for i in range(n)}
        for u, v, w in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)
        visited = set()
        stack = [0]
        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            for nb in adj_list[node]:
                if nb not in visited:
                    stack.append(nb)
        if len(visited) != n:
            print(f'  FAIL: tree not connected! reached {len(visited)}/{n} vertices')
            status = 'FAIL'

    return status


# ---- TEST 1: Single vertex ----
run_test('Single vertex (1x1)', [[0]])

# ---- TEST 2: Two vertices ----
run_test('Two vertices (2x2)', [
    [0, 5],
    [5, 0]
])

# ---- TEST 3: Triangle - MST should be 0-1(1) + 1-2(2) = 3 ----
run_test('Triangle (3x3), expect weight=3', [
    [0, 1, 3],
    [1, 0, 2],
    [3, 2, 0]
])

# ---- TEST 4: All equal weights (4 vertices) = 30 ----
run_test('All equal weights (4x4), expect weight=30', [
    [0, 10, 10, 10],
    [10, 0, 10, 10],
    [10, 10, 0, 10],
    [10, 10, 10, 0]
])

# ---- TEST 5: Very large weights ----
run_test('Large weights (3x3), expect weight=1000000', [
    [0, 999999, 1000000],
    [999999, 0, 1],
    [1000000, 1, 0]
])

# ---- TEST 6: 4 vertices, MST = 0-1(1) + 2-3(1) + 1-2(2) = 4 ----
run_test('4 vertices, expect weight=4', [
    [0, 1, 4, 3],
    [1, 0, 2, 5],
    [4, 2, 0, 1],
    [3, 5, 1, 0]
])

# ---- TEST 7: Star graph - center vertex 0 cheapest, MST = 1+2+3+4 = 10 ----
run_test('Star graph (5x5), expect weight=10', [
    [0, 1, 2, 3, 4],
    [1, 0, 100, 100, 100],
    [2, 100, 0, 100, 100],
    [3, 100, 100, 0, 100],
    [4, 100, 100, 100, 0]
])

# ---- TEST 8: Random 10x10 ----
random.seed(42)
n = 10
big = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(i + 1, n):
        w = random.randint(1, 100)
        big[i][j] = w
        big[j][i] = w
run_test('Random 10x10', big)

# ---- TEST 9: Random 50x50 (stress test) ----
random.seed(99)
n = 50
big2 = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(i + 1, n):
        w = random.randint(1, 10000)
        big2[i][j] = w
        big2[j][i] = w
run_test('Random 50x50 stress test', big2)

# ---- TEST 10: Weights of 1 everywhere (chain is optimal) ----
n = 6
ones = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        if i != j:
            ones[i][j] = 1
run_test('All weights=1 (6x6), expect weight=5', ones)

print()
print('All tests completed.')

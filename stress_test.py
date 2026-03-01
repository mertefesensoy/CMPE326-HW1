import random
import sys
import time

sys.path.insert(0, 'hw1')
from main import prim_mst

test_num = 0
print("Running continuous 50x50 random MST tests. Press Ctrl+C to stop.\n")

try:
    while True:
        test_num += 1
        n = 50
        matrix = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                w = random.randint(1, 10000)
                matrix[i][j] = w
                matrix[j][i] = w

        edges, weight = prim_mst(matrix)

        # Verify edge count
        if len(edges) != n - 1:
            print(f"FAIL test #{test_num}: expected {n-1} edges, got {len(edges)}")
            break

        # Verify weight sum
        if sum(w for _, _, w in edges) != weight:
            print(f"FAIL test #{test_num}: weight mismatch")
            break

        # Verify connectivity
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
            print(f"FAIL test #{test_num}: not connected, reached {len(visited)}/{n}")
            break

        # Verify edges exist in original matrix
        ok = True
        for u, v, w in edges:
            if matrix[u][v] != w:
                print(f"FAIL test #{test_num}: edge ({u},{v}) weight {w} not in matrix")
                ok = False
                break
        if not ok:
            break

        print(f"PASS #{test_num} | weight={weight}")

except KeyboardInterrupt:
    print(f"\nStopped after {test_num} tests. All passed!")

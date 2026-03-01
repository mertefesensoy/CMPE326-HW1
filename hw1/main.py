def read_adjacency_matrix(filename):
    with open(filename, 'r') as f:
        return [list(map(int, line.split())) for line in f]


def prim_mst(adj):
    n = len(adj)
    visited = {0}
    mst_edges = []
    total_weight = 0
    incrementTest1 = 0
    incrementTest2 = 0

    while len(visited) < n:
        min_weight = float('inf')
        min_edge = None

        for u in visited:
            for v in range(n):
                if v in visited or adj[u][v] == 0:
                    incrementTest1 += 1
                    continue
                if adj[u][v] < min_weight:
                    min_weight = adj[u][v]
                    min_edge = (u, v)
                    incrementTest2 += 1
        if min_edge is None:
            log = f"All edges from visited nodes have been checked. Total checks: {incrementTest1}, Valid edges found: {incrementTest2}"
            print(log)
            break

        u, v = min_edge
        visited.add(v)
        mst_edges.append((u, v, min_weight))
        total_weight += min_weight

    return mst_edges, total_weight


def write_mst_matrix(filename, mst_edges, n):
    matrix = [[0] * n for _ in range(n)]
    for u, v, w in mst_edges:
        matrix[u][v] = w
        matrix[v][u] = w

    with open(filename, 'w') as f:
        for row in matrix:
            f.write('\t'.join(str(x) for x in row) + '\n')


def main():
    adj = read_adjacency_matrix('udg.dat')
    n = len(adj)
    mst_edges, total_weight = prim_mst(adj)
    print(total_weight)
    write_mst_matrix('mst.dat', mst_edges, n)


if __name__ == '__main__':
    main()

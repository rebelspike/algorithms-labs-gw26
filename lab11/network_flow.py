"""Complete the Lab 11 max-flow TODO. Keep inputs unchanged."""
from collections import deque


def bfs_path(residual, source, sink):
    """Provided: return parents along a fewest-edge path, or None."""
    parent = [None] * len(residual)
    parent[source] = source
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in range(len(residual)):
            if parent[v] is None and residual[u][v] > 0:
                parent[v] = u
                if v == sink:
                    return parent
                queue.append(v)
    return None


def edmonds_karp(capacity, source, sink):
    """Return the maximum flow value and a matching flow matrix."""
    residual = [list(row) for row in capacity]
    total = 0
    parent = bfs_path(residual, source, sink)
    while parent is not None:
        bottleneck = float("inf")
        v = sink
        while v != source:
            u = parent[v]
            bottleneck = min(bottleneck, residual[u][v])
            v = u
        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= bottleneck
            residual[v][u] += bottleneck
            v = u
        total += bottleneck
        parent = bfs_path(residual, source, sink)

    flow = [
        [max(0, cap - remaining) for cap, remaining in zip(row, residual_row)]
        for row, residual_row in zip(capacity, residual)
    ]
    return total, flow


if __name__ == "__main__":
    from lab_checks import check_flow

    raise SystemExit(check_flow(edmonds_karp))

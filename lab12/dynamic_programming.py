"""Complete the two Lab 12 TODOs. Keep inputs unchanged."""


def floyd_warshall(weights):
    """Return all-pairs distances, or None if a negative cycle exists."""
    dist = [list(row) for row in weights]
    n = len(dist)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    if any(dist[i][i] < 0 for i in range(n)):
        return None
    return dist


def edit_distance(a, b):
    """Return the minimum number of insertions, deletions, and substitutions."""
    dp = [list(range(len(b) + 1))]
    dp.extend([i] + [0] * len(b) for i in range(1, len(a) + 1))
    for i, char_a in enumerate(a, 1):
        for j, char_b in enumerate(b, 1):
            dp[i][j] = min(
                dp[i - 1][j] + 1,
                dp[i][j - 1] + 1,
                dp[i - 1][j - 1] + (char_a != char_b),
            )
    return dp[-1][-1]


if __name__ == "__main__":
    from lab_checks import check_dp

    raise SystemExit(check_dp(floyd_warshall, edit_distance))

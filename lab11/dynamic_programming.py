"""Complete the four Lab 11 TODOs. Keep inputs unchanged."""


def knapsack_table(weights, values, capacity):
    """Return optimal values for every item prefix and capacity."""
    dp = [[0] * (capacity + 1) for _ in range(len(weights) + 1)]
    for i, (weight, value) in enumerate(zip(weights, values), 1):
        for room in range(capacity + 1):
            dp[i][room] = dp[i - 1][room]
            if weight <= room:
                dp[i][room] = max(dp[i][room], value + dp[i - 1][room - weight])
    return dp


def knapsack_items(dp, weights, capacity):
    """Return increasing item indices; skip the current item on ties."""
    items = []
    for i in range(len(weights), 0, -1):
        if dp[i][capacity] != dp[i - 1][capacity]:
            items.append(i - 1)
            capacity -= weights[i - 1]
    items.reverse()
    return items


def lcs_table(x, y):
    """Return LCS lengths for all pairs of prefixes."""
    c = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i, a in enumerate(x, 1):
        for j, b in enumerate(y, 1):
            if a == b:
                c[i][j] = c[i - 1][j - 1] + 1
            else:
                c[i][j] = max(c[i - 1][j], c[i][j - 1])
    return c


def lcs_sequence(c, x, y):
    """Return one LCS, moving up on mismatch ties."""
    i, j = len(x), len(y)
    chars = []
    while i > 0 and j > 0:
        if x[i - 1] == y[j - 1]:
            chars.append(x[i - 1])
            i -= 1
            j -= 1
        elif c[i - 1][j] >= c[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(chars))


if __name__ == "__main__":
    from lab_checks import check_dp

    raise SystemExit(check_dp(knapsack_table, knapsack_items, lcs_table, lcs_sequence))

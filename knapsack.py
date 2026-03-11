def knapsack_with_selection(merit_scores, seat_limit):
    n = len(merit_scores)
    dp = [[0]*(seat_limit+1) for _ in range(n+1)]

    for i in range(1, n+1):
        for w in range(1, seat_limit+1):
            dp[i][w] = max(
                dp[i-1][w],
                merit_scores[i-1] + dp[i-1][w-1]
            )

    # Backtracking
    selected = []
    w = seat_limit
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected.append(i)
            w -= 1

    return selected

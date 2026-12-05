def solution(m, n, puddles):
    dp = [[1] * n for _ in range(m)]
    for x, y in puddles:
        dp[x - 1][y - 1] = 0

    for i in range(1, m):
        if dp[i][0] == 0:
            continue
        dp[i][0] = dp[i - 1][0]
    for j in range(1, n):
        if dp[0][j] == 0:
            continue
        dp[0][j] = dp[0][j - 1]

    for i in range(1, m):
        for j in range(1, n):
            if dp[i][j] == 0:
                continue
            dp[i][j] = (dp[i - 1][j] + dp[i][j - 1]) % 1_000_000_007
    
    return dp[m - 1][n - 1]
def egg_drop(eggs, floors):
    dp = [[0] * (floors + 1) for _ in range(eggs + 1)]

    for i in range(1, eggs + 1):
        dp[i][1] = 1

    for j in range(1, floors + 1):
        dp[1][j] = j

    for i in range(2, eggs + 1):
        for j in range(2, floors + 1):
            dp[i][j] = float('inf')

            for k in range(1, j + 1):
                result = 1 + max(
                    dp[i - 1][k - 1],
                    dp[i][j - k]
                )

                dp[i][j] = min(dp[i][j], result)

    return dp[eggs][floors]


eggs = 2
floors = 100

print(egg_drop(eggs, floors))
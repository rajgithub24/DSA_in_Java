class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        lis = {}
        def dfs(i, a):
            if a == amount:
                return 1
            if a > amount or i == len(coins):
                return 0
            if (i, a) in lis:
                return lis[(i, a)]
            take = dfs(i, a + coins[i])
            skip = dfs(i+ 1, a)
            lis[(i, a)] = take + skip
            return lis[(i, a)]
        return dfs(0, 0)
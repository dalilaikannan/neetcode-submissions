class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_right = 0
        suffix = [0] * len(prices)

        for i in range(len(prices)-1, -1, -1):
            max_right = max(max_right, prices[i])
            suffix[i] = max_right

        max_profit = 0
        for i in range(len(suffix)):
            max_profit = max(max_profit, suffix[i] - prices[i])
            print(max_profit)

        return max_profit
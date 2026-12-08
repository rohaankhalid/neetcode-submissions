class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        for i in range(len(prices) - 1):
            curProfit = 0
            for j in range(i + 1, len(prices)):
                if prices[j] - prices[i] < 0:
                    curProfit = max(0, curProfit)

                if prices[j] - prices[i] > 0:
                    curProfit = max(curProfit, prices[j] - prices[i])

            maxProfit = max(maxProfit, curProfit)

        return maxProfit
             
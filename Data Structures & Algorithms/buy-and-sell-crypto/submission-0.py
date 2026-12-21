class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        maxProfit = 0
        minsoFar = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                if prices[r] - prices[l] > maxProfit:
                    maxProfit = prices[r] - prices[l]
                else:
                    r += 1
            else:
                l = r
                r += 1
        
        return maxProfit
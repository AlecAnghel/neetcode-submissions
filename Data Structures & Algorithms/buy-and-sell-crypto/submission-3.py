class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # use a sliding window
        res = 0
        i = 0
        j = 1
        while j < len(prices):
            if prices[j] > prices[i]:
                res = max(res, prices[j] - prices[i])
                j += 1
            else:
                i = j
                j += 1

        return res
        
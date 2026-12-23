class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        l = 0
        r = len(heights) - 1

        while l < r:
            hL, hR = heights[l], heights[r]
            area = min(hL, hR) * (r - l)
            res = max(res, area)

            if hL < hR:
                l += 1
            else:
                r -= 1
        
        return res

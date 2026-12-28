class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        l = 0
        r = len(heights) - 1
        
        while l < r:
            area = (r - l) * min(heights[l], heights[r])
            res = max(area, res)

            if heights[l] > heights[r]:
                r -= 1
                continue
            else:
                l += 1
                continue
        
        return res

        
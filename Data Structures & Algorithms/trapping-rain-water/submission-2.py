class Solution:
    def trap(self, height: List[int]) -> int:
        # we want to keep track of the water contained at each index
        
        if not height: return 0 # return 0 for an empty list

        # intialize pointers
        l, r = 0, len(height) - 1

        # intilaize current maxLeft and current maxRight
        maxLeft, maxRight = height[l], height[r]

        #intialize result
        res = 0

        # loop through the array
        while l < r:
            if height[l] < height[r]: # left is the bottleneck
                l += 1
                maxLeft = max(maxLeft, height[l])
                res += maxLeft - height[l]
            else:
                r -= 1
                maxRight = max(maxRight, height[r])
                res += maxRight - height[r]

        return res
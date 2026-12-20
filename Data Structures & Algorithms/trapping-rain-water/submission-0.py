class Solution:
    def trap(self, height: List[int]) -> int:
        # O(n) memory solution
        # we need to know max left and right height of each position
        maxLeft = [0] * len(height)
        maxRight = [0] * len(height)
        minRL = [0] * len(height)

        for i in range(1, len(height)):
            maxLeft[i] = max(maxLeft[i - 1], height[i - 1])
            
        for i in range(len(height) - 2, -1, -1):
            maxRight[i] = max(maxRight[i + 1], height[i + 1])

        for i in range(len(height)):
            minRL[i] = min(maxLeft[i], maxRight[i])

        storedWater = [0] * len(height)
        for i in range(len(height)):
            val = minRL[i] - height[i]
            if val < 0:
                val = 0
            storedWater[i] = val

        return sum(storedWater)

           

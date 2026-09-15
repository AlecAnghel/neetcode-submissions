class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        # create an array of size n
        res = [1] * n

        # For each of the indexs in the array calculate the pre-fixes (whatever comes before them)
        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        
        # Now multiply each index by the post-fixes (whatever comes after them)
        postfix = 1
        for i in range(n-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        
        return res



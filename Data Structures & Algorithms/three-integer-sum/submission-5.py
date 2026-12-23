class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)
        k = 0
        
        while k < len(nums) - 2:
            l = k + 1
            r = len(nums) - 1
            while l < r:
                val = nums[k] + nums[l] + nums[r]

                if val == 0:
                    triplets = [nums[k], nums[l], nums[r]]

                    if triplets in res:
                        l += 1
                        r -= 1
                        continue
                    else:
                        res.append(triplets)
                        l += 1
                        r -= 1
                if val < 0:
                    l += 1
                    continue
                if val > 0:
                    r -= 1
                    continue
            k += 1
            
        return res
                


        
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        k = 0
        res = []
        nums = sorted(nums)   

        while k < len(nums) - 2:
            l = k + 1
            r = len(nums) - 1
            while l < r:
                val = nums[k] + nums[l] + nums[r]
                if val == 0:
                    triplet = [nums[k], nums[l], nums[r]]
                    if triplet not in res:
                        res.append(triplet)
                    
                    l += 1
                    r -= 1
                elif val > 0:
                    r -= 1
                else:
                    l += 1
                
            k += 1
            
        return res

        
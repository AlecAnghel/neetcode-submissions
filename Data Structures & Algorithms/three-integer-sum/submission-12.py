class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        k = 0
        res = []
        nums.sort()

        while k < len(nums) - 2:
            i = k + 1
            j = len(nums) - 1
            while i < j:
                val = nums[k] + nums[i] + nums[j]
                if val == 0:
                    triplet  = [nums[k], nums[i], nums[j]]
                    if triplet not in res:
                        res.append(triplet)

                    i += 1
                    j -= 1
                elif val < 0:
                    i += 1
                elif val > 0:
                    j -= 1
            
            k += 1
        
        return res
                
                
        
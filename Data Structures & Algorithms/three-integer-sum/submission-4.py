class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sortedN = sorted(nums)
        res = []

        for k in range(len(nums) - 2):
            i = k + 1
            j = len(nums) - 1
            while i < j:
                val = sortedN[k] + sortedN[i] + sortedN[j]
                if val == 0:
                    triplet = [sortedN[k], sortedN[i], sortedN[j]]
                    if triplet not in res:
                        res.append(triplet)

                    j -= 1
                    i += 1
                elif val < 0:
                    i += 1
                else:
                    j -= 1
            
        return res
                    

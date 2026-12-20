class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        numSorted = sorted(nums)
        res = []

        for k in range(len(nums) - 2):
            i = k + 1
            j = len(nums) - 1
            while i < j:
                val = numSorted[k] + numSorted[i] + numSorted[j]
                if val == 0:
                    triplet = [numSorted[k], numSorted[i], numSorted[j]]
                    if triplet not in res:
                        res.append([numSorted[k], numSorted[i], numSorted[j]])
                    j -= 1
                    i += 1
                elif val < 0:
                    i += 1
                else:
                    j -= 1

            
        return res
        
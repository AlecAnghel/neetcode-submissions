class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        myDict = {}

        for idx, val in enumerate(nums):
            complement = target - val

            if complement in myDict:
                return [myDict[complement], idx]
            else:
                myDict[val] = idx

        
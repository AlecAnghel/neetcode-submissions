class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        l = 0
        r = len(numbers) - 1

        res = []

        while l < r:
            if numbers[l] + numbers[r] > target:
                r -= 1
                continue
            if numbers[l] + numbers[r] < target:
                l += 1
                continue
            else:
                return [l + 1, r + 1]
        
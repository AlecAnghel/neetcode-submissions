class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1

        while l < r:
            val = numbers[l] + numbers[r]

            if val > target:
                r -= 1
                continue
            elif val < target:
                l += 1
                continue
            else:
                return [l + 1, r + 1]
        
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1

        while l < r:
            vL, vR = numbers[l], numbers[r]
            val = vL + vR

            if val < target:
                l += 1
                continue
            elif val > target:
                r -= 1
                continue
            else:
                return [l + 1, r + 1]
        
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # our list to return
        res = []

        # 3 cases: Multiple Zero's => product is always 0
        zero_count = nums.count(0)

        if zero_count > 1:
            return [0] * len(nums)
        
        # Case 2: No Zero's => product is just the multiplication of all values

        if zero_count == 0:
            max_val = 1
            for num in nums:
                max_val *= num
            
            for num in nums:
                res.append(int(max_val / num))
        
        # Case 3: Exactly One Zero => when we get to that 0, the total is the max

        if zero_count == 1:
            max_val = 1
            for num in nums:
                if num == 0:
                    continue
                else:
                    max_val *= num
            
            for num in nums:
                if num == 0:
                    res.append(max_val)
                else:
                    res.append(0)

        return res

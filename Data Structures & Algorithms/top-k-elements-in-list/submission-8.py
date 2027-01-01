class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use a reverse bucket sort
        # the # of appearences is the index, the numbers at that index are their appearences

        res = []
        freq = [[] for i in range(len(nums) + 1)]
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) +  1
        
        for val, idx in count.items():
            freq[idx].append(val)
        
        for i in range(len(freq) - 1, 0, -1):
            for j in freq[i]:
                res.append(j)
                if len(res) == k:
                    return res
        
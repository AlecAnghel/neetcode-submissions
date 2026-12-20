class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use a reverse bucket sort
        count = {} # dict that assigns each number to how many times it appears
        freq = [[] for i in range(len(nums) + 1)] # list that holds numbers with most appearences at the end

        for n in nums:
            count[n] = count.get(n, 0) + 1
        
        for n, c in count.items():
            freq[c].append(n)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)

                if len(res) == k:
                    return res
            
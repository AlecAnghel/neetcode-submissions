class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        pairs = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        for n, c in count.items():
            pairs[c].append(n)

        result = []
        for i in range(len(pairs) -1 ,0, -1):
            for n in pairs[i]:
                result.append(n)
                if len(result) == k:
                    return result

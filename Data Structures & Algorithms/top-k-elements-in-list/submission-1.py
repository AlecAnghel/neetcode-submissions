class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # reverse dict bucket sort
        # let the count of the things be the index and the numbers be the values
        # intialze the dict
        count = {}
        bucket = [[] for i in range(len(nums) + 1)]

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        
        for key, value in count.items():
            bucket[value].append(key)
        
        result = []
        for i in range(len(bucket) -1, 0, -1):
            for number in bucket[i]:
                result.append(number)
                if len(result) == k:
                    return result
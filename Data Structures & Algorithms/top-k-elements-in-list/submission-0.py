class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        apperance = {}

        # create a dict with each of the numbers and their apperances
        for num in nums:
            if num in apperance:
                apperance[num] += 1
            else:
                apperance[num] = 1

        sorted_dict = dict(sorted(apperance.items(), key=lambda item: item[1], reverse = True))

        result = []
        for i in range(k):
            result.append(list(sorted_dict.keys())[i])

        return result

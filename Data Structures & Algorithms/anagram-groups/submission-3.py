class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = {}

        for word in strs:
            key = [0] *26
            for c in word:
                idx = ord(c) - ord('a')
                key[idx] += 1
            
            key = tuple(key)

            if key in count:
                count[key].append(word)
            else:
                count[key] = [word]
            
        return list(count.values())

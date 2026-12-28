class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}

        for word in strs:
            key = [0] * 26

            for char in word:
                key[ord(char) - ord('a')] += 1
            
            key = tuple(key)

            if key in res:
                res[key].append(word)
            else:
                res[key] = [word]
            
        return list(res.values())

            

        
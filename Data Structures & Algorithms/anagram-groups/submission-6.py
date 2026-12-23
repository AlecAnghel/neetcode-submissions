class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}

        for word in strs:
            key = [0] * 26
            for char in word:
                key[ord(char) - ord('a')] += 1
            key = tuple(key)

            if key in seen:
                seen[key].append(word)
            else:
                seen[key] = [word]
        
        return list(seen.values())
        
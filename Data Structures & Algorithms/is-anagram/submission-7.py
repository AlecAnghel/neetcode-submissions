class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {}

        for i in range(len(s)):
            count[s[i]] = count.get(s[i], 0) + 1
        
        for i in range(len(t)):
            count[t[i]] = count.get(t[i], 0) -1
        
        for val in count.values():
            if val != 0:
                return False
        
        return True
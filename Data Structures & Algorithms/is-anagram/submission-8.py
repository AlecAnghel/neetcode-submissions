class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count = {}

        # base check
        if len(s) != len(t):
            return False

        for i in range(len(s)):
            count[s[i]] = count.get(s[i], 0) + 1
        
        for i in range(len(t)):
            count[t[i]] = count.get(t[i], 0) - 1
        
        for v in count.values():
            if v != 0:
                return False
        
        return True
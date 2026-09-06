class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if s and t are not same length, they cannot be anagrams
        if len(s) != len(t):
            return False
        
        # create a dict of all chars and the number of times they appear in S
        dictS = {}
        for i in range(len(s)):
            char = s[i]
            if char in dictS:
                dictS[char] += 1
            else:
                dictS[char] = 1

        for i in range(len(t)):
            char  = t[i]
            if char in dictS:
                dictS[char] -= 1
            else:
                return False
        
        for key in dictS:
            if dictS[key] != 0:
                return False
            
        return True
         
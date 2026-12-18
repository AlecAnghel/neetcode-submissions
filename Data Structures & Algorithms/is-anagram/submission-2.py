class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_sort = list(s)
        t_sort = list(t)
        
        s_sort.sort()
        t_sort.sort()

        return s_sort == t_sort


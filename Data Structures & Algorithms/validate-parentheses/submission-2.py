from collections import deque
class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0: return False

        stack = deque()
        starting = {"(", "[", "{"}
        closing = {")", "]", "}"}

        for c in s:
            if c in starting:
                stack.append(c)

            if c in closing:
                if not stack: return False
                match = stack.pop()
                if c == ')' and match != '(':
                    return False
                if c == ']' and match != '[':
                    return False                    
                if c == '}' and match != '{':
                    return False

        return not stack 
            
        
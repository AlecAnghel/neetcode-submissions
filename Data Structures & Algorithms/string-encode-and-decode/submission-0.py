class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += str(len(word)) + '#' + word

        return result

    def decode(self, s: str) -> List[str]:
        # our list to return
        result = []

        # a pointer i which tells us where in the string we are
        i = 0

        # iterate character by character
        while i < len(s):
            # pointer j that helps us find the delimeter
            j = i
            while s[j] != '#':
                j += 1
            
            # the size of the word is the int value from i to j
            size = int(s[i:j])

            # this gives us the entire string/word
            result.append(s[j+1 : j + 1 + size])

            # this is the begining of next word
            i = j + 1 + size
            
        return result



        



class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for word in strs:
            word_count = len(word)
            s += str(word_count) + "#" + word
        return s

    def decode(self, s: str) -> List[str]:
        out = []
        substr = ""
        numofchars = ""
        countdown = 0
        for letter in s:
            if letter == "#" and numofchars == "":
                for char in substr:
                    if ord(char) >= 48 and ord(char) <= 57:
                        numofchars += char
                countdown = 0
                substr = ""
            else:
                countdown += 1
                substr += letter

            if numofchars != "" and countdown == int(numofchars):
                out.append(substr)
                countdown = 0
                substr = ""
                numofchars = ""
        return out
                        
                



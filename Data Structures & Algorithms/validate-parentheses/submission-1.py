class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dictionary ={
            "(":")",
            "{":"}",
            "[":"]",
        }
        string = "({["

        if len(s)%2!=0:
            return False

        for m in range(len(s)):
            if m == 0 and s[m] in string:
                stack.append(s[m])
                continue
            if s[m] in string:
                stack.append(s[m])
            elif len(stack) != 0 and s[m] == dictionary[stack[len(stack)-1]]:
                stack.pop()
            else:
                return False
        if len(stack) == 0:
            return True
        return False
        
            
                
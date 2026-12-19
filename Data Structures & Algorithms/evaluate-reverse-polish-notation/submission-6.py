class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        signs = ["+", "-", "*", "/"]
        stack = []
        for item in tokens:
            if item in signs:
                b = int(stack.pop())
                a = int(stack.pop())
                if item == "+":
                    stack.append(a+b)
                elif item == "-":
                    stack.append(a-b)
                elif item == "*":
                    stack.append(a*b)
                elif item == "/":
                    stack.append(a/b)
            else:
                stack.append(int(item))
        return int(stack.pop())
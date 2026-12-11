class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for character in tokens:
            try:
                stack.append(int(character))
            except ValueError:
                if character == "+":
                    addition = stack[-2] + stack[-1]
                    stack.pop()
                    stack.pop()
                    stack.append(addition)
                if character == '-':
                    sub = stack[-2] - stack[-1]
                    stack.pop()
                    stack.pop()
                    stack.append(sub)
                if character == '*':
                    mult = stack[-2] * stack[-1]
                    stack.pop()
                    stack.pop()
                    stack.append(mult)
                if character == '/':
                    div = int(stack[-2] / stack[-1])
                    stack.pop()
                    stack.pop()
                    stack.append(div)
        return stack.pop()


        
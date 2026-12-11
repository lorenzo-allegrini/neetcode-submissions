class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        ans = 0
        for character in tokens:
            stack.append(character)
            if len(stack) > 2 and stack[-1] in ['+', '-', '*', '/']:
                operator = stack.pop()
                sec_ele = int(stack.pop())
                first_ele = int(stack.pop())
                if operator == '+':
                    stack.append(first_ele + sec_ele)
                elif operator == '-':
                    stack.append(first_ele - sec_ele)
                elif operator == '*':
                    stack.append(first_ele * sec_ele)
                else:
                    stack.append(first_ele / sec_ele)
        
        return int(stack[0])

        
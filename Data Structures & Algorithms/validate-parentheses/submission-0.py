class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for character in s:
            stack.append(character)
            if stack[-2:] == ['(',')'] or stack[-2:] == ['{','}'] or stack[-2:] == ['[',']']:
                stack.pop()
                stack.pop()
        return len(stack) == 0
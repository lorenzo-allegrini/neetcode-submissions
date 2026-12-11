class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        dictionary = {'(' : ')',
                        '{' : '}',
                        '[' : ']'
        }
        for character in s:
            if character in dictionary:
                stack.append(character)
            elif len(stack) > 0 and dictionary[stack[-1]] == character:
                stack.pop()
            elif character not in dictionary and len(stack) >= 0:
                return False
            else:
                continue
        return len(stack) == 0

        
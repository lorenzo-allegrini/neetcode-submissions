class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        if len(temperatures) == 0:
            return []
        stack = [0]

        result = [0 for _ in range(len(temperatures))]
        for index, temp in enumerate(temperatures[1:]):
            while len(stack) > 0 and temp > temperatures[stack[-1]]:
                result[stack[-1]] = index + 1 - stack[-1]
                stack.pop()
            
            stack.append(index+1)

        return result


                
            



        
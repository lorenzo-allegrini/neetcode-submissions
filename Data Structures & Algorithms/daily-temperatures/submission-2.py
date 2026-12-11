class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0 for _ in range(len(temperatures))]
        waiting_indices = []
        for index, temp in enumerate(temperatures):
            if index == 0:
                waiting_indices.append(index)
            else:
                while len(waiting_indices) > 0 and temp > temperatures[waiting_indices[-1]]:
                    result[waiting_indices[-1]] = index - waiting_indices[-1]
                    waiting_indices.pop()
                waiting_indices.append(index)


        
        return result
                
        
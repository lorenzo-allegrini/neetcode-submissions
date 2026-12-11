class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        dic_to_keep_track = {}
        sorted_pos = sorted(position, reverse = True)
        for i, pos in enumerate(position):
            dic_to_keep_track[pos] = i
        for _ in sorted_pos:
            car_arriv_time = (target - _) / speed[dic_to_keep_track[_]]
            while stack and car_arriv_time < stack[-1]:
                # then the earlier car gets blocked and arriv_time is the one previous
                car_arriv_time = stack[-1]
                stack.append(car_arriv_time)
            stack.append(car_arriv_time)    
        
        return len(set(stack))
                
                







        
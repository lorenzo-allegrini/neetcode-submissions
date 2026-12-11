class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        sorted_positions = sorted(zip(position, speed), reverse = True)
        fleets = []

        for position, sped in sorted_positions:
            arriv_time = (target - position) / sped
            
            if not fleets or arriv_time > fleets[-1]:
                fleets.append(arriv_time)

        
        return len(fleets)
            
            
            

        
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)

        fleets = []

        for pos, spd in cars:
            arrival_time = (target - pos) / spd

            if not fleets or arrival_time > fleets[-1]:
                fleets.append(arrival_time)

        return len(fleets)
                
                







        
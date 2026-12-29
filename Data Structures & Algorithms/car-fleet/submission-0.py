class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [[p, s] for p, s in zip(position, speed)]
        slowest, fleet = 0, 0
        
        for p, s in sorted(cars)[::-1]:
            time = (target - p) / s
            if time > slowest:
                fleet += 1
                slowest = time
        return fleet
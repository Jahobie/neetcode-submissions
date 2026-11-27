class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        def time_to_reach_target(target, car):
            p, s = car
            result = (target - p) / s
            return result

        cars = [(p, s) for p, s in zip(position,speed)]
        cars.sort()

        if not cars:
            return 0
            
        stack = []
        fleets = 0
        for i in range(len(cars) - 1, -1, -1):
            car = cars[i]
            if not stack:
                stack.append(car)
                continue
            else:
                if time_to_reach_target(target, car) <= time_to_reach_target(target, stack[-1]):
                    # Car behind is faster or equal time; it joins the fleet ahead
                    continue
                else:
                    # Car behind is slower; it starts a new fleet
                    fleets += 1
                    stack.pop()
                    stack.append(car)
        
        fleets += len(stack)
        return fleets
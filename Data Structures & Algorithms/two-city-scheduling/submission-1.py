class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        n = len(costs) // 2
        cost = 0

        # Sort by the profit/loss of choosing city A over city B
        costs.sort(key=lambda x: x[0] - x[1])

        city_a = 0
        city_b = 0
        for a, b in costs:
            if city_a < n:
                cost += a
                city_a += 1
            else:
                cost += b
                city_b += 1
            

        
        return cost
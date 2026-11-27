'''

for every ith station. 

can we get to all other stations?

how to tell without checking every single station's entire path (brute force)?

start at a station i

does it cost more to go from i to i + 1 or come from i - 1?

can we greedily choose cheapest start?

find cheapest start and see if we can make a circle


cheapest start is the minimum gas - cost

start at station i


i = 0
gas = [1,2,3], cost = [2,3,2]\

gas = 1 cost = 2 net = -1

forward cost = (gas[i] - cost[i])
get the max( forawrd_cost, gas[i-1] - cost[i - 1])

              -1,                   3 - 2 = 1


goal = i = 2

max(forawrd_cost, gas[i-1] - cost[i - 1])

     -1 + 1 = 0        2 - 3 = -1

goal i = 2





if a sation cant be a start
what should happen? if a station can be a start
what should happen?

- if it cant see if station before can?
- if it can 


maybe iteratethrough till we find the cheapest station to start?


[1, 7, 14, 1] [1, 6, 14 2]
sum = 24        sum = 23

possible? yes cheapest start is answer

[2, 7, 14, 1] [1, 6, 14 4]
sum = 24        sum = 25

possible? no 

sum(gas) must be > sum(cost)


fimd cheapest start


'''

class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        
        if sum(gas) < sum(cost):
            return -1
        
        total = 0
        res = 0

        for i in range(len(gas)):
            total += (gas[i] - cost[i])

            if total < 0:
                total = 0
                res = i + 1
            
        return res


        



        

            

        
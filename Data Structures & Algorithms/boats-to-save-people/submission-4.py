'''
[2, 3 ,2, 3, 2] limit = 3

[2], [3], [2], [3] , [2]
boats = 5

[5, 1, 4, 2], limit = 6
[1, 2 ,4 ,5]
       l  r

[1, 2, 2, 3, 3] limit = 3
       l     r

[3, 5, 3, 4] limit = 5
[3, 3, 4, 5]
  l           r

  boats = 1
  [3, 3, 4, 5]
    r


  boats = 2
  [3, 3, 4, 5]
    l   r

  boats = 3
  [3, 3, 4, 5]
    r  l
'''
class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        l, r = 0, len(people) - 1

        boats =0
        if len(people) < 2:
            return boats + 1

        
        while r >= l:
            if people[r] == limit:
                boats += 1
                r -= 1
            
            elif people[l] + people[r] > limit and people[r] - people[l] < people[l]:
                boats += 1
                r -= 1

            else:
                boats += 1
                l += 1
                r -= 1

        return boats




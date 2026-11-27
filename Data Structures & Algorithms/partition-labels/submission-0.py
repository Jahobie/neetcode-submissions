'''
Have counter of unique characters in s

as we iterate through s, for each unique character continue expanding window until all instances of that charcter are in window

we can safely keep expanding even if new charcters enter window because each suibstring needs every instance of that charcter anyways

if a new unique charcter enters we need a way to track that and ensure all instances of that charcter are also in the substring

ex:

x -> count(x) = 3 seen = 1
y -> new charcater seen = 1 

Have to expand until seen(x), seen(y) = count(x), count(y)

repeat for any character unique that enters the window

does this break anywhere?

ex: xyxxyzbzbbisxl

answer: [13,1]

would not break here

continue from left to right until all x's are accounted for

last unique is l 

but how to track all unique charcters at once wihtout iterating over and over?

I guess do i really need to track all of them? I just need to track one of them until all occurences are in window and do that for the next one i can increment l after r maybe

whats timne comp of that can I make that O(n)?

ex:
xyxxyzbzbbisl
l
r

xyxxyzbzbbisl seen[x] = 1 seen[y] == 1, but just while seen[x] != count[x] r += 1
l
 r

gets me:
xyxxyzbzbbisl seen[x] = count[x], seen[y] = 1 count[y] = 2
l  
   r

so have maybe a stack tracking all the letters that are in window once one reaches its count, pop it, l = r, and then incremeent r again until all in window are met



'''
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        res = []
        count = Counter(s)
        window = set()
        seen = defaultdict(int)

        l, r = 0, 0
        
        while r < len(s):
            count[s[r]] -= 1

            if count[s[r]] > 0:
                if s[r] not in window:
                    window.add(s[r])
            
            if count[s[r]] == 0:
                window.discard(s[r])
            
            if not window:
                res.append(r - l + 1)
                l = r + 1
            r += 1
        return res
            













            
                




            
        



        
        
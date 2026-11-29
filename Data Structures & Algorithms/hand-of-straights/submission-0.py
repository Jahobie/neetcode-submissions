'''
[1,2,4,2,3,5,3,4]

1 2 2 3 3 4 4 5  counts 1: 1, 2: 2, 3: 3, 4: 2, 5: 1

1 2 2 3 3 4 4 5  counts 1: 0, 2: 2, 3: 3, 4: 2, 5: 1
i
nxt = 1 + 1 = 2
whil 2 in counts and counts[2] > 0 and group < groupSize

1 2 2 3 3 4 4 5  counts 1: 0, 2: 1, 3: 3, 4: 2, 5: 1
i
group = 1
'''
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        counts = Counter(hand)
        hand.sort()
        group = 0
        c = 0
        for i, card in enumerate(hand):
            if counts[card] > 0:
                counts[card] -= 1
                nxt = card + 1
                group = 1
                while nxt in counts and counts[nxt] > 0 and group < groupSize:
                    counts[nxt] -= 1 
                    group += 1
                    nxt += 1
                if group < groupSize:
                    return False
                size = 0
        return True






        
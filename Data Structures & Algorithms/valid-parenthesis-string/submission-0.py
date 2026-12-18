'''
"((**)"
counts = {(: 2, ): 1, *:2}

"(((*)"
counts = {(:3, ): 1, *: 1}

maybe use stack to iterate through s, append every opening paren, if we reach a closing paren and top of stack has an opening its valid
If we reach a closing with no opening paren in stack, if count of the '*' charcter is > 1 we can still count it as valid and decrement count

If theres more cclosing than opening?
"(**)))"
counts = {(:1, *: 2, ): 3}

stack = (
we reach ) at i = 3
pop from stack, theres an opening. 

we reach next closing, no opening but theres count(*) = 2 so decremenet and continue, works for that string

Issue:
"()))**"

this should be false the asterisks need to be before the closing.

Can I safely append asterisks as opening paren and track how many times I did that? if numAsterisks = len(stack) in end its valid solution

or does there being more or less ( vs ) tell me anything?

maybe just simply tarck a seenSoFar counter? if we've seen enough easterisk to cover the opening or closing should be valuid, wouldnt even need dict.

s="((**)" failed test case:

stack = (
stack = ( (
seen = 1
seen = 2
c == ): if stack, stack.pop()

i see issue, opening bracket remians insde the stack we need to accouint for aterisk covering opening as well.
maybe track index of asterisk?

doesnt work because when I get to a paren I cant just check the set or array for every asterisk with an index before current one thats too slow.

What if I count and see theres more ( or ) first?

I know Ill need to reserve asterisk for the one with less. so I can treat asterisk as closing if theres more open and open if theres more closing?
 13 mins left
'''
class Solution:
    def checkValidString(self, s: str) -> bool:
        stack1, stack2 = [], []

        for i, c in enumerate(s):
            if c == '(':
                stack1.append(i)
                continue
            if c == '*':
                stack2.append(i)
                continue
            if stack1:
                stack1.pop()
                continue
            elif stack2:
                stack2.pop()
                continue
            else:
                return False
        while stack1:
            if stack2 and stack2[-1] > stack1[-1]:
                stack1.pop()
                stack2.pop()
            else:
                return False
        return True
            
            

'''
why no work here:

"((**)"

more open so 
'''


        
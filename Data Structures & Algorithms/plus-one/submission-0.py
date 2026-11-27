class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        res = []
        number = ""
        
        for num in digits:
            number += str(num)
        
        add_one = str(int(number) + 1)

        for num in add_one:
            res.append(int(num))

        return res


            

        
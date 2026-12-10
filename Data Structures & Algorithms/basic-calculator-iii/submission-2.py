class Solution:
    def calculate(self, s: str) -> int:
        s = s.replace(" ", "")

        def truncate_div(a: int, b: int) -> int:
            quotient = abs(a) // abs(b)
            return -quotient if (a < 0) != (b < 0) else quotient

        def evaluate(i):
            stack = []
            op = "+"  # The first value gets added to the stack.

            while i < len(s):
                # Read one complete value.
                if s[i] == "(":
                    num, i = evaluate(i + 1)
                else:
                    start = i
                    while i < len(s) and s[i].isdigit():
                        i += 1
                    num = int(s[start:i])

                # Apply the operator that came before this value.
                if op == "-":
                    stack.append(-num)
                elif op == "+":
                    stack.append(num)
                elif op == "/":
                    last = stack.pop()
                    stack.append(truncate_div(last, num))
                elif op == "*":
                    last = stack.pop()
                    stack.append(last * num)

                if i == len(s):
                    break
                if s[i] == ")":
                    return sum(stack), i + 1

                op = s[i]
                i += 1

            return sum(stack), i

        result, _ = evaluate(0)
        return result
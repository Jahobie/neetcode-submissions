class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operands = set(['+', '-', '*', '/'])
        stack = []

        for token in tokens:
            agg = stack[-1] if stack else 0
            if token not in operands:
                stack.append(int(token))

            if token == '+':
                b = stack.pop()
                a = stack.pop()
                stack.append(a + b)
            elif token == '-':
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)
            elif token == '*':
                b = stack.pop()
                a = stack.pop()
                stack.append(a * b)
            elif token == '/':
                b = stack.pop()
                a = stack.pop()
                # int() truncates float division toward zero
                stack.append(int(a / b))

        return stack[-1] if stack else 0



        
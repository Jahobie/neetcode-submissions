class Solution:
    def isValid(self, s: str) -> bool:
        # mapping of opening -> closing brackets
        bracket_map = {
            '(': ')',
            '[': ']',
            '{': '}'
        }
        stack = []

        for char in s:
            if char in bracket_map:
                # it's an opening bracket: push it
                stack.append(char)
            else:
                # it's a closing bracket: there must be an opening to match
                if not stack:
                    return False
                last_open = stack.pop()
                # check if the popped opening matches this closing
                if bracket_map[last_open] != char:
                    return False

        # if anything left unclosed, it's invalid
        return not stack

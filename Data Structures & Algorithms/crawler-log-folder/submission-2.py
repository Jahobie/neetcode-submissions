class Solution:
    def minOperations(self, logs: List[str]) -> int:
        stack = []

        for log in logs:
            if log != "../" and log != "./":
                stack.append(log)
            
            if log == "../" and len(stack) > 0:
                stack.pop()
            
        return len(stack) if stack else 0

        
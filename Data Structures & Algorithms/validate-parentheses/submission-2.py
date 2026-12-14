class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []

        for i, k in enumerate(s):
            if len(stack) > 0:
                if k == ']' and stack[-1] == '[' and len(stack) > 0:
                    stack.pop()
                elif k == '}' and stack[-1] == '{' and len(stack) > 0:
                    stack.pop()
                elif k == ')' and stack[-1] == '(' and len(stack) > 0:
                    stack.pop()
                else:
                    stack.append(k)
            else:
                stack.append(k)
        
        return stack == []
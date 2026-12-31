class Solution:
    def isValid(self, s: str) -> bool:
        top = ''
        stack = []
        if s:
            for element in s:
                if element == '(' or element == '[' or element == '{':
                    stack.append(element)

                elif element == '}':
                    if top == '{':
                        stack.pop()
                    else:
                        stack.append(element)
                elif element == ']':
                    if top == '[':
                        stack.pop()
                    else:
                        stack.append(element)
                elif element == ')':
                    if top == '(':
                        stack.pop()
                    else:
                        stack.append(element)
                if stack:
                    top = stack[-1]
                else:
                    top = ''
        
        if not stack:
            return True

        else:
            return False
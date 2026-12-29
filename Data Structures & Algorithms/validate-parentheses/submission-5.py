class Solution:
    def isValid(self, s: str) -> bool:
        maps = { ')':'(', '}':'{' , ']':'['}
        stack = []
        for char in s:
            #if it is an opening bracket
            if char not in maps:
                stack.append(char)
                continue
            #closing bracket
            # if stack empty, means there is no opening bracket to match
            # if element in stack is not the matching opening bracket 
            if not stack or stack[-1] != maps[char]:
                return False
            
            # valid closing bracket, pop it out
            stack.pop()
        #if stack is not empty, return false
        return not stack

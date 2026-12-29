class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numstack = []

        for i in tokens:
            if i == "+":
                num1 = numstack.pop()
                num2 = numstack.pop()
                numstack.append(num1 + num2)
            elif i == "-":
                num1 = numstack.pop()
                num2 = numstack.pop()
                numstack.append(num2 - num1)
            elif i == "*":
                num1 = numstack.pop()
                num2 = numstack.pop()
                numstack.append(num1 * num2)
            elif i == "/":
                num1 = numstack.pop()
                num2 = numstack.pop()
                numstack.append(int(num2 / num1))
            else: 
                numstack.append(int(i))
        return numstack.pop()
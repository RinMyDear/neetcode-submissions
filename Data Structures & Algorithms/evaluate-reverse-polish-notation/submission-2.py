class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ans=[]
        operators=["+","-","*","/"]
        for i in range(len(tokens)):
            if tokens[i] not in operators:
                ans.append(int(tokens[i]))
            elif tokens[i]=="+":
                num1=ans.pop()
                num2=ans.pop()
                ans.append(num1+num2)
            elif tokens[i]=="-":
                num1=ans.pop()
                num2=ans.pop()
                ans.append(num2-num1)
            elif tokens[i]=="*":
                num1=ans.pop()
                num2=ans.pop()
                ans.append(num1*num2)
            elif tokens[i]=="/":
                num1=ans.pop()
                num2=ans.pop()
                ans.append(int(num2/num1))
        finalans=ans.pop()
        return finalans
class Solution:
    def isValid(self, s: str) -> bool:
        pair={")":"(","]":"[","}":"{"}
        stack=[]
        for i in s:
            if i in pair.values():
                stack.append(i)
            elif i in pair.keys():
                if stack==[] or pair[i]!=stack[-1]:
                    return False
                stack.pop()
        return stack==[]

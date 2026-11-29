class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pairs={")":"(","}":"{","]":"["}
        for punc in s:
            if punc in pairs.values():
                stack.append(punc)
            if punc in pairs.keys():
                if  not stack or stack[-1]!=pairs[punc]:
                    return False
                stack.pop()
        return stack==[]
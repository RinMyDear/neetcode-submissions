class Solution:
    def checkValidString(self, s: str) -> bool:
        length=len(s)
        small=0
        large=0
        for index in range(length):
            if s[index]=="(":
                small+=1
                large+=1
            elif s[index]==")":
                small-=1
                large-=1
            else:
                small-=1
                large+=1
            if large<0:
                return False
            small=max(0,small)
        return (small<=0<=large)


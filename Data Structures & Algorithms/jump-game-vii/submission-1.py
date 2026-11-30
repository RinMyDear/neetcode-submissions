class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        length=len(s)
        if s[-1]=="1":
            return False
        result=[False]*length
        result[0]=True
        for index in range(length):
            if result[index]==True:
                for add in range(minJump,maxJump+1):
                    if (index+add)<=length-1 and s[index+add]=="0":
                        result[index+add]=True
        return result[-1]==True
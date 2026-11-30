class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        length=len(s)
        if s[-1]=="1":
            return False
        result=[False]*length
        result[0]=True
        count=0
        for i in range(1,length):
            if i-minJump>=0:
                count+=result[i-minJump]
            if i-maxJump-1>=0:
                count-=result[i-maxJump-1]
            if s[i]=="0" and count>0:
                result[i]=True
        return result[-1]
class Solution:
    def checkValidString(self, s: str) -> bool:
        minopen=0
        maxopen=0
        for part in s:
            if part=="(":
                minopen+=1
                maxopen+=1
            if part==")":
                minopen-=1
                maxopen-=1
            if part=="*":
                maxopen+=1
                minopen-=1
            if maxopen<0:
                return False
            if minopen<0:
                minopen=0
        return minopen<=0<=maxopen
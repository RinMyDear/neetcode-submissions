class Solution:
    def numDecodings(self, s: str) -> int:
        length=len(s)
        result=[0]*(length+1)
        result[0]=1
        if s[0]!="0":
            result[1]=1
        for index in range(2,length+1):
            if s[index-1]!="0":
                result[index]+=result[index-1]
            if 10<=int(s[index-2:index])<=26:
                result[index]+=result[index-2]
        return result[length]
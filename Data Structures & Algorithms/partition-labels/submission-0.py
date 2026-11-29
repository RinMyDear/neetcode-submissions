class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        d1=dict()
        length=len(s)
        for index in range(length):
            d1[s[index]]=index
        result=[]
        start=0
        end=0
        newS=0
        while newS<length:
            end=max(end,d1[s[start]])
            if start==end:
                result.append(len(s[newS:end+1]))
                newS=end+1
            start+=1
        return result

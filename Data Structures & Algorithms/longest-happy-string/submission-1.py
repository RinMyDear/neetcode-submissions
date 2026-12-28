from heapq import heappush,heappop
class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        heap=[]
        if a>0:
            heappush(heap,(-a,"a"))
        if b>0:
            heappush(heap,(-b,"b"))
        if c>0:
            heappush(heap,(-c,"c"))
        result=""
        while heap:
            count,letter=heappop(heap)
            if len(result)<2 or (result[-1]!=letter or result[-2]!=letter):
                result+=letter
                count+=1
                if count<0:
                    heappush(heap,(count,letter))
            elif len(result)>=2 and (result[-1]==letter and result[-2]==letter):
                if heap:
                    count1,letter1=heappop(heap)
                    result+=letter1
                    count1+=1
                    if count1<0:
                        heappush(heap,(count1,letter1))
                    heappush(heap,(count,letter))
                else:
                    break
        return result
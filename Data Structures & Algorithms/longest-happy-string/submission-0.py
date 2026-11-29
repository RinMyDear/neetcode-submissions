from heapq import heappop,heappush
class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        heap=[]
        if a>0:
            heappush(heap,(-a,"a"))
        if b>0:
            heappush(heap,(-b,"b"))
        if c>0:
            heappush(heap,(-c,"c"))
        output=""
        while heap:
            num,letter=heappop(heap)
            if len(output)>=2 and letter==output[-1] and letter==output[-2]:
                if len(heap)==0:
                    continue
                else:
                    num1,letter1=heappop(heap)
                    output+=letter1
                    if num1+1!=0:
                        heappush(heap,(num1+1,letter1))
                    heappush(heap,(num,letter))
            else:
                output+=letter
            
                if num+1!=0:
                    heappush(heap,(num+1,letter))
        return output




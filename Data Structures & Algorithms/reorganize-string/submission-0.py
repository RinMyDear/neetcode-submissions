from heapq import heappush,heappop
class Solution:
    def reorganizeString(self, s: str) -> str:
        heap=[]
        count={}
        length=len(s)
        for letter in s:
            if letter not in count:
                count[letter]=1
            else:
                count[letter]+=1
        for letter,freq in count.items():
            heappush(heap,(-freq,letter))
        result=""
        i=0
        while i<length:
            if i==0 or (i>0 and heap[0][1]!=result[-1]):
                freq,letter=heappop(heap)
                result+=letter
                if freq+1!=0:
                    heappush(heap,(freq+1,letter))
            elif heap[0][1]==result[-1]:
                if len(heap)==1:
                    return ""
                else:
                    freq1,letter1=heappop(heap)
                    freq2,letter2=heappop(heap)
                    result+=letter2
                    if freq2+1!=0:
                        heappush(heap,(freq2+1,letter2))
                    heappush(heap,(freq1,letter1))
            i+=1
        return result
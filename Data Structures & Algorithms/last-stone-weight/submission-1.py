from heapq import heappush,heappop
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap=[]
        for stone in stones:
            heappush(heap,-stone)
        while len(heap)>1:
            s1=-heappop(heap)
            s2=-heappop(heap)
            if s1==s2:
                pass
            elif s1<s2:
                s2-=s1
                heappush(heap,-s2)
            elif s1>s2:
                s1-=s2
                heappush(heap,-s1)
        if heap:
            return -heap[0]
        else:
            return 0
from heapq import heappush, heappop
class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips=sorted(trips,key=lambda x:x[1])
        heap=[]
        people=0
        for trip in trips:
            while heap and heap[0][0]<=trip[1]:
                people-=heap[0][1]
                heappop(heap)
            people+=trip[0]
            if people>capacity:
                return False
            heappush(heap,(trip[2],trip[0]))
        return True
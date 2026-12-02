from heapq import heappush,heappop
class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda x:x[1])
        heap=[]
        passenger=0
        for i in trips:
            while heap and heap[0][0]<=i[1]:
                destination,number=heappop(heap)
                passenger-=number
            heappush(heap,(i[2],i[0]))
            passenger+=i[0]
            if passenger>capacity:
                return False
        return True
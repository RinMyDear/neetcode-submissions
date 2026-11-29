from heapq import heappush,heappop
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap=[]
        for point in points:
            dis=(point[0]**2)+(point[1]**2)
            if len(heap)<k:
                heappush(heap,(-dis,point))
            elif len(heap)==k:
                if -dis>heap[0][0]:
                    heappop(heap)
                    heappush(heap,(-dis,point))
        allp=[]
        for i in range(len(heap)):
            allp.append(heap[i][1])
        return allp
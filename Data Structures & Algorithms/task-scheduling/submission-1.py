from heapq import heappush,heappop
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        queue=deque()
        heap=[]
        dict1={}
        for task in tasks:
            if task not in dict1:
                dict1[task]=1
            else:
                dict1[task]+=1
        for i in dict1.values():
            heappush(heap,-i)
        time=0
        while heap or queue:
            if heap:
                item=-heappop(heap)
                if item>1:
                    queue.append((item-1,time+n))
            if queue and queue[0][1]==time:
                cooled,_=queue.popleft()
                heappush(heap,-cooled)
            time+=1
        return time
            
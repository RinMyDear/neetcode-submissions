from heapq import heapify, heappush, heappop
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        dict1={}
        heap=[]
        queue=deque()
        time=0
        for task in tasks:
            if task not in dict1:
                dict1[task]=1
            else:
                dict1[task]+=1
        for val in dict1.values():
            heappush(heap,-val)
        while queue or heap:
            time+=1
            while queue and queue[0][1]<=time:
                task=queue.popleft()
                heappush(heap,-task[0])
            if heap:
                most=-heappop(heap)
                most-=1
                if most>0:
                    queue.append([most,time+n+1])
        return time
        
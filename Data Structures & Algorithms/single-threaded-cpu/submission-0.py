from heapq import heappush,heappop
class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        for i in range(len(tasks)):
            tasks[i].append(i)
        tasks.sort(key=lambda x:x[0])
        heap=[]
        finalresult=[]
        time=0
        count=0
        while count < len(tasks) or heap:
            if count<len(tasks) and not heap:
                time=max(time,tasks[count][0])
            while count<len(tasks) and tasks[count][0]<=time:
                enqueue,duration,index=tasks[count]
                heappush(heap,(duration,index))
                count+=1
            duration,index=heappop(heap)
            time+=duration
            finalresult.append(index)
        return finalresult 
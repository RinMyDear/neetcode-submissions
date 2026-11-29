from heapq import heappop,heappush
class MedianFinder:

    def __init__(self):
        self.maxheap=[]
        self.minheap=[]

    def addNum(self, num: int) -> None:
        # 1. 插入新数字
        if not self.maxheap or num <= -self.maxheap[0]:
            heappush(self.maxheap, -num)
        else:
            heappush(self.minheap, num)

        # 2. 平衡两个 Heap
        if len(self.maxheap) - len(self.minheap) > 1:
            maxnum = -heappop(self.maxheap)
            heappush(self.minheap, maxnum)

        elif len(self.minheap) - len(self.maxheap) > 1:
            minnum = heappop(self.minheap)
            heappush(self.maxheap, -minnum)

    def findMedian(self) -> float:
         # 3. 计算当前 Median
        if len(self.minheap) == len(self.maxheap):
            return (self.minheap[0] - self.maxheap[0]) / 2

        elif len(self.maxheap) > len(self.minheap):
            return -self.maxheap[0]

        else:
            return self.minheap[0]
        
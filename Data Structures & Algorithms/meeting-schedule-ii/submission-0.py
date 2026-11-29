"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
from heapq import heappush,heappop
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals=sorted(intervals,key=lambda x:x.start)
        heap=[]
        count=1
        for index in range(len(intervals)):
            if not heap:
                heappush(heap,intervals[index].end)
            else:
                if intervals[index].start<heap[0]: 
                    heappush(heap,intervals[index].end)
                elif heap and intervals[index].start>=heap[0]:
                    heappop(heap)
                    heappush(heap,intervals[index].end)
        return len(heap)

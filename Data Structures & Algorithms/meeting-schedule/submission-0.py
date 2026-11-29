"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        attend=True
        intervals=sorted(intervals,key=lambda x:x.start)
        for index in range(len(intervals)-1):
            if intervals[index].end>intervals[index+1].start:
                attend=False
                break
            else:
                pass
        return attend
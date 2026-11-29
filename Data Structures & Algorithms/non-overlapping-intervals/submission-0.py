class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals=sorted(intervals,key=lambda x:x[0])
        count=0
        result=[]
        for index in range(len(intervals)):
            if index==0:
                result.append(intervals[index])
            elif index!=0:
                if result[-1][1]>intervals[index][0]:
                    if result[-1][1]<=intervals[index][1]:
                        pass
                    elif result[-1][1]>intervals[index][1]:
                        result.pop()
                        result.append(intervals[index])
                else:
                    result.append(intervals[index])
        return (len(intervals)-len(result))
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals=sorted(intervals,key=lambda x:x[0])
        result=[]
        for index in range(len(intervals)):
            if index==0:
                result.append(intervals[index])
            elif index!=0:
                if result[-1][1]>=intervals[index][0]:
                    result.append([min(result[-1][0],intervals[index][0]),max(result[-1][1],intervals[index][1])])
                    result.pop(-2)
                else:
                    result.append(intervals[index])
        return result
        
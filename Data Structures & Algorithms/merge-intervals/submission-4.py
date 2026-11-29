class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        result=[]
        intervals=sorted(intervals,key=lambda x:x[0])
        for index in range(len(intervals)):
            if index==0:
                result.append(intervals[index])
            elif index!=0:
                if intervals[index][0]<=result[-1][1]:
                    result.append([min(result[-1][0],intervals[index][0]),max(intervals[index][1],result[-1][1])])
                    result.pop(-2)
                else:
                    result.append(intervals[index])
        return result
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result=[[]]
        nums.sort()
        for num in nums:
            newsub=[]
            for i in result:
                newsub.append(i+[num])
            result.extend(newsub)
        set1=set()
        for j in result:
            j=tuple(j)
            set1.add(j)
        final=[list(item) for item in set1]
        return final
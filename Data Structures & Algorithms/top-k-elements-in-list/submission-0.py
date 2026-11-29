class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1={}
        answer=[]
        for i in nums:
            if i not in dict1:
                dict1[i]=1
            else:
                dict1[i]+=1
        dict2=dict(sorted(dict1.items(),key=lambda x:x[1],reverse=True))
        list1=list(dict2.keys())
        for order in range(k):
            answer.append(list1[order])
        return answer
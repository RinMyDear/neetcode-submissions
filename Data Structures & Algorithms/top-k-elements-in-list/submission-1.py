class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1={}
        for i in nums:
            if i in dict1:
                dict1[i]+=1
            else:
                dict1[i]=1
        sorted_dict=sorted(dict1.items(),key=lambda x:x[1],reverse=True)
        answer=[]
        for j in range(k):
            answer.append(sorted_dict[j][0])
        return answer
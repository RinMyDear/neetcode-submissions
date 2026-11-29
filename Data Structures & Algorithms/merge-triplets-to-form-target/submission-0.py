class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        length=len(triplets)
        result=[-2**30]*3
        for index in range(length):
            if triplets[index][0]>target[0] or triplets[index][1]>target[1] or triplets[index][2]>target[2]:
                pass
            else:
                result[0]=max(result[0],triplets[index][0])
                result[1]=max(result[1],triplets[index][1])
                result[2]=max(result[2],triplets[index][2])
        return result==target
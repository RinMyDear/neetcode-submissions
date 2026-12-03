class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix={0:1}
        count=0
        sum1=0
        for num in nums:
            sum1+=num
            if (sum1-k) in prefix:
                count+=prefix[sum1-k]
            if sum1 in prefix:
                prefix[sum1]+=1
            else:
                prefix[sum1]=1
        return count
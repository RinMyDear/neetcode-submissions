class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        length=len(arr)
        count=1
        all_time_high=1
        for index in range(1,length):
            if index==1 and arr[1]!=arr[0]:
                count+=1
            if arr[index]==arr[index-1]:
                count=1
            elif (index>=2 and arr[index]<arr[index-1] and arr[index-1]>arr[index-2]) or (index>=2 and arr[index]>arr[index-1] and arr[index-1]<arr[index-2]):
                count+=1
            else:
                count=2
            all_time_high=max(all_time_high,count)
        return all_time_high
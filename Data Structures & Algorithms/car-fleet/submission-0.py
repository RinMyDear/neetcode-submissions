class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        time=dict()
        for index in range(len(position)):
            time[position[index]]=(target-position[index])/speed[index]
        position.sort(reverse=True)
        count=0
        i=0
        while i<len(position):
            count+=1
            maxtime=time[position[i]]
            j=i+1
            while j<len(position) and time[position[j]]<=maxtime:
                j+=1
            i=j
        return count


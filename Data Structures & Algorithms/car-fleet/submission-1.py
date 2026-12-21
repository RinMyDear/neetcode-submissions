class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        time={}
        for index in range(len(position)):
            time[position[index]]=(target-position[index])/speed[index]
        position=sorted(position,reverse=True)
        count=1
        maxtime=time[position[0]]
        for j in range(1,len(position)):
            if time[position[j]]<=maxtime:
                pass
            else:
                maxtime=time[position[j]]
                count+=1

        return count
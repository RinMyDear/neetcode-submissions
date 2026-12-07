class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        col={5:0,10:0,20:0}
        for bill in bills:
            if bill==5:
                col[5]+=1
            elif bill==10:
                col[10]+=1
                if col[5]==0:
                    return False
                else:
                    col[5]-=1
            elif bill==20:
                col[20]+=1
                if col[10]>=1 and col[5]>=1:
                    col[10]-=1
                    col[5]-=1
                elif col[5]>=3:
                    col[5]-=3
                else:
                    return False
        return True
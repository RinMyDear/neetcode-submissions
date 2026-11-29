class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack=[]
        a=asteroids
        length=len(asteroids)
        stack.append(a[0])
        for index in range(1,length):
            alive=True
            while stack and stack[-1]>0 and a[index]<0:
                if abs(stack[-1])==abs(a[index]):
                    alive=False
                    stack.pop()
                    break
                elif abs(stack[-1])>abs(a[index]):
                    alive=False
                    break
                else:
                    stack.pop()
            if alive==True:
                stack.append(a[index])
        return stack
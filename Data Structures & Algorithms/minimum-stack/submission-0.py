class MinStack:

    def __init__(self):
        self.stack=[]
        self.minnum=[]
    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minnum==[]:
            self.minnum.append(val)
        else:
            minimum=min(val,self.minnum[-1])
            self.minnum.append(minimum)
        return None
    def pop(self) -> None:
        self.minnum.pop()
        self.stack.pop()
        return None
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minnum[-1]
        

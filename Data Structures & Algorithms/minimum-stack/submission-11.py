class MinStack:
     
    
    def __init__(self):
        self.stack=[]
        self.minn=[]
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minn)==0:
            self.minn.append(val)
        
        elif val <= self.minn[-1]:
            self.minn.append(val)


    def pop(self) -> None:
        if self.minn[-1]==self.stack[-1]:
            self.minn.pop()

        self.stack.pop(-1)
    def top(self) -> int:
        return self.stack[-1]    

    def getMin(self) -> int:
        return self.minn[-1]
        

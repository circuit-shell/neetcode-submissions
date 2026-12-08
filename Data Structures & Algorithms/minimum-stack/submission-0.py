class MinStack:

    def __init__(self):
        self.valStack= []
        self.minStack= []

    def push(self, val: int) -> None:
        self.valStack.append(val)
        if not self.minStack or val < self.minStack[-1]:
            self.minStack.append(val)
        else:
            self.minStack.append(self.minStack[-1])
        return None
        

    def pop(self) -> None:
        self.minStack.pop()
        return self.valStack.pop()

    def top(self) -> int:
        return self.valStack[-1]
        

    def getMin(self) -> int:
        return self.minStack[-1]
        

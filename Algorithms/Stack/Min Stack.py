class MinStack:
    
    def __init__(self):
        self.arr = []
        self.current_min=[]

    def push(self, val: int) -> None:
            if len(self.current_min)==0 or self.current_min[-1]>=val:
                self.current_min.append(val)
            self.arr.append(val)
            return
    def pop(self) -> None:
            if self.current_min[-1]==self.arr[-1]:
                self.current_min.pop()
            self.arr.pop()
            return None

    def top(self) -> int:
        return self.arr[-1]

    def getMin(self) -> int:
        return self.current_min[-1]


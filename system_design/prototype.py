import copy

class Prototype:
    def __init__(self,):
        self.data = []
    def clone(self):
        return copy.deepcopy(self)
    
obj = Prototype()
print(obj.clone())
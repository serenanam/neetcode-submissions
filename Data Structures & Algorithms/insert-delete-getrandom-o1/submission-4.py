class RandomizedSet:

    def __init__(self):
        self.items = {}
        self.arr = []

    def insert(self, val: int) -> bool:
        if val in self.items:
            return False
        self.arr.append(val)
        self.items[val] = len(self.arr) - 1
        return True

    def remove(self, val: int) -> bool:
        if val in self.items:
            last = self.arr[-1]
            ind = self.items[val]
            self.arr[ind] = last
            self.items[last] = ind
            del self.items[val]
            self.arr.pop()
            return True
        return False

    def getRandom(self) -> int:
        ind = random.randint(0, len(self.arr)-1)
        return self.arr[ind]
        



# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
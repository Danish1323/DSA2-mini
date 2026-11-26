class BruteForce:
    def __init__(self, arr):
        # keep a copy of the original array
        self.arr = list(arr)
        self.n = len(self.arr)

    def update(self, idx, val):
        if idx < 0 or idx >= self.n:
            raise IndexError("Index out of range")
        self.arr[idx] = val

    def query(self, l, r):
        if l < 0 or r >= self.n or l > r:
            raise IndexError("Invalid query range")
        total = 0
        for i in range(l, r + 1):
            total += self.arr[i]
        return total

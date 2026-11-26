class PrefixSum:
    def __init__(self, arr):
        self.arr = list(arr)
        self.n = len(self.arr)
        self.pref = [0] * (self.n + 1)
        self._build()

    def _build(self):
        # pref[i] stores sum of arr[0..i-1]
        self.pref[0] = 0
        for i in range(self.n):
            self.pref[i + 1] = self.pref[i] + self.arr[i]

    def update(self, idx, val):
        if idx < 0 or idx >= self.n:
            raise IndexError("Index out of range")
        self.arr[idx] = val
        # static prefix sum has to rebuild from idx onwards (or full array)
        for i in range(idx, self.n):
            self.pref[i + 1] = self.pref[i] + self.arr[i]

    def query(self, l, r):
        if l < 0 or r >= self.n or l > r:
            raise IndexError("Invalid query range")
        return self.pref[r + 1] - self.pref[l]

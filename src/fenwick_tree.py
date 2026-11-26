class FenwickTree:
    def __init__(self, arr):
        self.arr = list(arr)
        self.n = len(self.arr)
        # 1-based indexing for the BIT array
        self.tree = [0] * (self.n + 1)
        for i in range(self.n):
            self._add(i, self.arr[i])

    def _add(self, idx, delta):
        i = idx + 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)

    def update(self, idx, val):
        if idx < 0 or idx >= self.n:
            raise IndexError("Index out of range")
        diff = val - self.arr[idx]
        self.arr[idx] = val
        self._add(idx, diff)

    def _prefix_sum(self, idx):
        # sum from 0 to idx (inclusive)
        res = 0
        i = idx + 1
        while i > 0:
            res += self.tree[i]
            i -= i & (-i)
        return res

    def query(self, l, r):
        if l < 0 or r >= self.n or l > r:
            raise IndexError("Invalid query range")
        if l == 0:
            return self._prefix_sum(r)
        return self._prefix_sum(r) - self._prefix_sum(l - 1)

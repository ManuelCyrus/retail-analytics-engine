class DynamicArray:
    def __init__(self):
        self.capacity = 2
        self.size = 0
        self.data = [None] * self.capacity

    def append(self, value):
        if self.size == self.capacity:
            self._resize()
        self.data[self.size] = value
        self.size += 1

    def _resize(self):
        self.capacity *= 2
        new_data = [None] * self.capacity
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data

    def get(self, index):
        return self.data[index]

    def __len__(self):
        return self.size


class HashTable:
    def __init__(self, size=2003):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        idx = self._hash(key)
        bucket = self.table[idx]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))

    def get(self, key):
        idx = self._hash(key)
        for k, v in self.table[idx]:
            if k == key:
                return v
        return None

    def keys(self):
        res = []
        for bucket in self.table:
            for k, _ in bucket:
                res.append(k)
        return res


class MaxHeap:
    def __init__(self):
        self.data = []

    def insert(self, value):
        self.data.append(value)
        self._up(len(self.data) - 1)

    def _up(self, i):
        p = (i - 1) // 2
        if i > 0 and self.data[i][1] > self.data[p][1]:
            self.data[i], self.data[p] = self.data[p], self.data[i]
            self._up(p)

    def extract_max(self):
        if not self.data:
            return None
        root = self.data[0]
        self.data[0] = self.data[-1]
        self.data.pop()
        self._down(0)
        return root

    def _down(self, i):
        largest = i
        l = 2*i + 1
        r = 2*i + 2

        if l < len(self.data) and self.data[l][1] > self.data[largest][1]:
            largest = l
        if r < len(self.data) and self.data[r][1] > self.data[largest][1]:
            largest = r

        if largest != i:
            self.data[i], self.data[largest] = self.data[largest], self.data[i]
            self._down(largest)
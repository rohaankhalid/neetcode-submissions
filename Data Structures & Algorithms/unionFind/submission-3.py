class UnionFind:
    
    def __init__(self, n: int):
        self.par = {}
        self.rank = {}
        self.components = n

        for i in range(n):
            self.par[i] = i
            self.rank[i] = 0

    def find(self, x: int) -> int:
        while x != self.par[x]:
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x

    def isSameComponent(self, x: int, y: int) -> bool:
        p1, p2 = self.find(x), self.find(y)
        if p1 == p2:
            return True
        return False

    def union(self, x: int, y: int) -> bool:
        if self.isSameComponent(x, y):
            return False

        p1, p2 = self.find(x), self.find(y)

        if self.rank[p1] > self.rank[p2]:
            self.par[p2] = p1
        elif self.rank[p2] > self.rank[p1]:
            self.par[p1] = p2
        else:
            self.par[p1] = p2
            self.rank[p2] += 1

        self.components -= 1
        return True

    def getNumComponents(self) -> int:
        return self.components

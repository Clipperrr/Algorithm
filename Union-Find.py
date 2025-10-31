class UnionFind:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.size = [1 for _ in range(n)]
        self.offset = [0 for _ in range(n)]

    def find(self, x):
        if self.parent[x] != x:
            original_parent = self.parent[x]
            self.parent[x] = self.find(self.parent[x])
            self.offset[x] += self.offset[original_parent]      #Recursively add the Offset
        return self.parent[x]

    def check(self, x, y):
        return self.find(x) == self.find(y)

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x != root_y:
            self.parent[root_y] = root_x
            self.offset[root_y] = self.size[root_x]
            self.size[root_x] += self.size[root_y]

    def distance(self, x, y):
        return abs(self.offset[x] - self.offset[y]) - 1


n = int(input())
uf = UnionFind(10 ** 5)
for _ in range(n):
    ope = input().split()
    ope[1], ope[2] = int(ope[1]), int(ope[2])
    if ope[0] == 'M':
        uf.union(int(ope[1]), int(ope[2]))
    else:
        if not uf.check(int(ope[1]), int(ope[2])):
            print("-1")
        else:
            print(uf.distance(int(ope[1]), int(ope[2])))

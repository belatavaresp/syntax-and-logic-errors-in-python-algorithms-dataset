class DisjointSet:
    def __init__(self, n):
        self.parent = [None] * n
        self.size = [1] * n
        for i in range(n):
            self.parent[i] = i

    def find_set(self, a):
            if self.parent[a] != a:
                self.parent[a] = self.find_set(self.parent[a])
            return self.parent[a]

def kruskal(n, edges, ds):
    edges.sort(key=lambda edge: edge.weight)
    mst = []

    for edge in edges:
        set_u = ds.findSet(edge.u)
        set_v = ds.findSet(edge.v)
        if set_u != set_v:
            ds.merge_set(set_u, set_v)
            mst.append(edge)
            if len(mst) == n-1:
                break
    return sum([edge.weight for edge in mst])

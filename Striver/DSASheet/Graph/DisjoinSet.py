class DisjoinSet:
    def __init__(self, n) -> None:
        self.size = [0]*(n+1)
        self.par = [i for i in range(n + 1)]
    
    def findUPar(self, n):
        if self.par[n] != n:
            self.par[n] = self.findUPar(self.par[n])
        
        return self.par[n]
    
    def unionBySize(self, u, v):
        ult_par_u = self.findUPar(u)
        ult_par_v = self.findUPar(v)
        if self.size[v] > self.size[u]:
            self.par[u] = ult_par_v
            self.size[ult_par_v] += self.size[ult_par_u]
        else:
            self.par[v] = ult_par_u
            self.size[ult_par_u] += self.size[ult_par_v]

if __name__ == '__main__':
    # 1 based index
    ds = DisjoinSet(7)
    ds.unionBySize(1, 2)
    ds.unionBySize(2, 3)
    ds.unionBySize(4, 5)
    ds.unionBySize(6, 7)
    ds.unionBySize(5, 6)
    
    if ds.findUPar(3) == ds.findUPar(7):
        print("Same")
    else:
        print("Not Same")
        
    ds.unionBySize(3, 7)
    
    if ds.findUPar(3) == ds.findUPar(7):
        print("Same")
    else:
        print("Not Same")

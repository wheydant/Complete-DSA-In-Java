from typing import List


class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")]*n
        prices[src] = 0
        
        for i in range(k + 1):
            tmpPrice = prices.copy()
            updated = False # Minor update helps a lot
            for s, d, p in flights:
                if prices[s] == float("inf"):
                    continue
                if prices[s] + p < tmpPrice[d]:
                    tmpPrice[d] = prices[s] + p
                    updated = True
            
            if not updated:
                break

            prices = tmpPrice
        return -1 if prices[dst] == float("inf") else prices[dst]
    
    def findCheapestPriceBFS(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for _ in range(n)]
        for a, b, price in flights:
            adj[a].append((b, price))

        q = []
        price = [float("inf")] * n

        price[src] = 0
        q.append((0, 0, src))

        while q:
            length, curp, cur = q.pop(0)

            for neighbour, p in adj[cur]:
                if curp + p < price[neighbour] and length < k + 1:
                    price[neighbour] = curp + price
                    q.append((length + 1, price[neighbour], neighbour))

        if price[dst] == float("inf"):
            return -1
        return price[dst]
    
if __name__ == '__main__':
    print(Solution().findCheapestPrice(4, [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], 0, 3, 1))
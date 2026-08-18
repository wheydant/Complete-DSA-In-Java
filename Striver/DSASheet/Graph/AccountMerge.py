from collections import defaultdict
from typing import List


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        n = len(accounts)
        par = list(range(n))
        size = [1]*n

        vis = {} # email -> account index

        def find_par(x):
            if par[x] != x:
                par[x] = find_par(par[x])
            
            return par[x]

        for i in range(n):
            for email in accounts[i][1:]:
                if email in vis:
                    # Union by size
                    ulp_u = find_par(vis[email])
                    ulp_v = find_par(i)

                    if size[ulp_v] > size[ulp_u]:
                        size[ulp_v] += size[ulp_u]
                        par[ulp_u] = ulp_v
                    else:
                        size[ulp_u] += size[ulp_v]
                        par[ulp_v] = ulp_u
                
                else:
                    vis[email] = i
                    size[i] += 1
                    
        # Creating an ans
        groups = defaultdict(set)
        for i in range(n):
            root = find_par(i)
            for email in accounts[i][1:]:
                groups[root].add(email)
        
        ans = []
        for root, emails in groups.items():
            name = accounts[root][0]
            ans.append([name] + sorted(emails))

        return ans

if __name__ == '__main__':
    print(Solution().accountsMerge([["John","johnsmith@mail.com","john_newyork@mail.com"],["John","johnsmith@mail.com","john00@mail.com"],["Mary","mary@mail.com"],["John","johnnybravo@mail.com"]]))
class Solution:
    def LongestBitonicSequence(self, arr):
        n = len(arr)

        inccahe, deccache = {}, {}
        #LIS ending at i
        def inchelper(i):
            if i in inccahe:
                return inccahe[i]
            inc = 1
            for j in range(i):
                if arr[j] < arr[i]:
                    inc = max(inc, 1 + inchelper(j))
            
            inccahe[i] = inc
            return inc

        #LDS starting at index i
        def dechelper(i):
            if i in deccache:
                return deccache[i]
            dec = 1
            for j in range(i + 1, n):
                if arr[j] < arr[i]:
                    dec = max(dec, 1 + dechelper(j))
            
            deccache[i] = dec
            return dec
        maxi = 0
        for i in range(n):
            maxi = max(maxi, inchelper(i) + dechelper(i) - 1)
        
        return maxi
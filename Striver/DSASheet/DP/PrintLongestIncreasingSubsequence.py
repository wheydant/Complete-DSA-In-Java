class Solution:
    def longestIncreasingSubsequence(self, arr):
        n = len(arr)

        if n == 0:
            return []

        cache = {}

        def helper(i):
            if i in cache:
                return cache[i]

            maxi = 1
            for j in range(i + 1, n):
                if arr[j] > arr[i]:
                    maxi = max(maxi, 1 + helper(j))

            cache[i] = maxi
            return maxi
        subStr = []
        maxLen = 0
        startIdx = -1

        for i in range(n):
            curLen = helper(i)
            if curLen > maxLen:
                maxLen = curLen
                startIdx = i

        subStr.append(arr[startIdx])

        # Reconstruct the LIS
        remaining = maxLen - 1
        prevIdx = startIdx

        for i in range(startIdx + 1, n):
            if arr[i] > arr[prevIdx] and helper(i) >= remaining:
                subStr.append(arr[i])
                prevIdx = i
                remaining -= 1

                if remaining == 0:
                    break

        return subStr
print(Solution().longestIncreasingSubsequence([10, 22, 9, 33, 21, 50, 41, 60, 80]))
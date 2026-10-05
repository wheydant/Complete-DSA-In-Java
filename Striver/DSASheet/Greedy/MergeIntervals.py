class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        merged = []
        intervals.sort(key=lambda interval: interval[0])
        # print(intervals)
        merged.append(intervals[0])
        
        for i in range(1, len(intervals)):
            lastMerged = merged[-1]
            newMerge = intervals[i]
            isMerged = False
            if newMerge[0] <= lastMerged[1]:
                isMerged = True
                lastMerged[1] = max(lastMerged[1], newMerge[1])
            
            if isMerged:
                merged.pop()
                merged.append(lastMerged)
            else:
                merged.append(newMerge)
        
        return merged

print(Solution().merge([[1,3],[2,6],[8,10],[15,18]]))
print(Solution().merge([[4,7],[1,4]]))
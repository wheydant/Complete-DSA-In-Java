class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        opIntervals = []
        
        if not intervals:
            return [newInterval]

        isMerged = False
        isMerging = False
        merged = []
        toMergedStart = newInterval[0]
        toMergedEnd = newInterval[1]
        
        for interval in intervals:
            start = interval[0]
            end = interval[1]
            # New interval has already been inserted
            if isMerged:
                opIntervals.append(interval)
                continue
            # Currently merging overlapping intervals
            if isMerging:
                if toMergedEnd < start:
                    # No more overlap
                    opIntervals.append([toMergedStart, toMergedEnd])
                    opIntervals.append(interval)
                    isMerging = False
                    isMerged = True
                else:
                    # Extend merged interval
                    toMergedEnd = max(toMergedEnd, end)
            # Not merging yet
            else:
                if end < toMergedStart:
                    # Current interval comes completely before newInterval
                    opIntervals.append(interval)
                elif start > toMergedEnd:
                    # Current interval comes completely after newInterval
                    opIntervals.append([toMergedStart, toMergedEnd])
                    opIntervals.append(interval)
                    
                    isMerged = True
                else:
                    #Overlap
                    isMerging = True
                    toMergedStart = min(toMergedStart, start)
                    toMergedEnd = max(toMergedEnd, end)
        # New interval has not been inserted yet
        if not isMerged:
            opIntervals.append([toMergedStart, toMergedEnd])
        return opIntervals
class EasySolution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        i = 0
        n = len(intervals)

        # 1. Add intervals completely before newInterval
        while i < n and intervals[i][1] < newInterval[0]:
            result.append(intervals[i])
            i += 1

        # 2. Merge overlapping intervals
        while i < n and intervals[i][0] <= newInterval[1]:
            # Main Logic
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1

        # 3. Add merged newInterval
        result.append(newInterval)

        # 4. Add remaining intervals
        while i < n:
            result.append(intervals[i])
            i += 1

        return result
print(Solution().insert([[1,3],[6,9]], [2,5]))
print(Solution().insert([[1,2],[3,5],[6,7],[8,10],[12,16]], [4,8]))
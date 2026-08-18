from collections import defaultdict, deque
from typing import List


class Solution:
    # Nicely Put question, giving adj list with underline by find a cycle
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        
        indegree = [0]*numCourses
        
        for course, pre in prerequisites:
            adj[pre].append(course)
            indegree[course] += 1
        
        q = deque()
        
        for i in range(numCourses):
            if indegree[i] == 0:
                #Enter all the starting courses
                q.append(i)
        
        taken = 0
        
        while q:
            cur = q.popleft()
            taken += 1
            
            for nei in adj[cur]:
                indegree[nei] -= 1
                # Only append when all the courses pre-requisite for that courses are taken
                if indegree[nei] == 0:
                    q.append(nei)
        
        return taken == numCourses

if __name__ == '__main__':
    print(Solution().canFinish(5 , [[1,4],[2,4],[3,1],[3,2]]))
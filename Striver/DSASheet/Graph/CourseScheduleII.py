from collections import defaultdict, deque
from typing import List


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = [0]*numCourses
        
        adj = defaultdict(list)
        for course, pre in prerequisites:
            indegree[course] += 1
            adj[pre].append(course)
        
        q = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
            
        taken = 0
        courses = []

        while q:
            cur = q.popleft()
            taken += 1

            courses.append(cur)

            for nei in adj[cur]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)

        return courses if taken == numCourses else []
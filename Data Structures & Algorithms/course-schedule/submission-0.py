from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        graph = [[] for _ in range(numCourses)]
        indegree = [0 for _ in range(numCourses)]
        q = deque()
        processed = 0

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        for idx, degree in enumerate(indegree):
            if degree == 0:
                q.append(idx)
        
        while q:
            processed += 1
            node = q.popleft()
            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    q.append(neighbor)

        return processed == numCourses

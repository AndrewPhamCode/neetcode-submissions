from collections import deque 
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #number of edges pointing into it
        indegree = [0] * numCourses
        #list of nodes it has an edge to, for each edge 
        adj = [[] for i in range(numCourses)]
        for course, pre in prerequisites:
            adj[pre].append(course)
            indegree[course] += 1
        
        q = deque()
        #classes with no prereq
        for n in range(numCourses):
            if indegree[n] == 0:
                q.append(n)
        done = 0 
        while q:
            curr = q.popleft()
            done += 1 
            for nxt in adj[curr]:
                indegree[nxt] -= 1 
                if indegree[nxt] == 0:
                    q.append(nxt)
        
        return done == numCourses
        



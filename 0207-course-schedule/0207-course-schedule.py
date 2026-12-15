class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjacencyList=[[] for _ in range(numCourses)]
        indegree = [0]*numCourses
        for u, v in prerequisites:
            adjacencyList[u].append(v)
            indegree[v]+=1

        queue=deque([i for i in range(numCourses) if indegree[i] == 0])
        visited=[]

        while queue:
            current=queue.popleft()
            visited.append(current)

            for i in adjacencyList[current]:
                indegree[i]-=1
                if indegree[i]==0:
                    queue.append(i)
        
        return len(visited) == numCourses
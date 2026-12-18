class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #Creating adjacency list
        adjList = defaultdict(list)
        for a, b in prerequisites:
            adjList[b].append(a)
        
        visited = set()
        curVisiting = set()
        ordering = []
        def dfs(node):
            if node in curVisiting:
                return False
            if node in visited:
                return True
            curVisiting.add(node)
            for neighbor in adjList[node]:
                if not dfs(neighbor):
                    return False
            adjList[node] = []
            curVisiting.remove(node)
            visited.add(node)
            ordering.append(node)
            return True
        for i in range(numCourses):
            if not dfs(i):
                return []
        return ordering[::-1]


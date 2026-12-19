class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        disjointSets = [-1] * n
        numSets = n
        def find(n):
            if disjointSets[n] < 0:
                return n
            disjointSets[n] = find(disjointSets[n])
            return disjointSets[n]
        def union(n1, n2):
            n1, n2 = find(n1), find(n2)
            if n1 == n2:
                return False
            totalSize = disjointSets[n1] + disjointSets[n2]
            if disjointSets[n1] < disjointSets[n2]:
                disjointSets[n1] = totalSize
                disjointSets[n2] = n1
            else:
                disjointSets[n2] = totalSize
                disjointSets[n1] = n2
            return True
        for n1, n2 in edges:
            if not union(n1, n2):
                return False
            numSets -= 1
        return True if numSets == 1 else False
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        return edges[0][1]
        
"""
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d = defaultdict(int)
        for i in range(len(edges)):
            for j in range(len(edges[0])):
                d[edges[i][j]] += 1
        for k,v in d.items():
            if v == len(edges):
                return k
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        return edges[0][1]
"""
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges)+1
        seen=[]
        for u,v in edges:
            if u in seen:
                return u
            elif v in seen:
                return v
            seen.append(u)
            seen.append(v)
            
            
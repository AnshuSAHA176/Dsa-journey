class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        result = []
        m = len(land)
        if m == 0:
            return result
        n = len(land[0])

        def dfs(row: int, col: int, group: list):
            if row < 0 or row >= m or col < 0 or col >= n or land[row][col] == 0:

                
                return
            
            land[row][col] = 0

            group[2] = max(group[2],row)
            group[3] = max(group[3],col)

            direction = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for dr, dc in direction:
                dfs( row=row + dr, col=col + dc,group=group)
            return group

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1:
                    group=[i,j,i,j]
                    dfs(row=i, col=j, group=group)
                    result.append(group)
        return result

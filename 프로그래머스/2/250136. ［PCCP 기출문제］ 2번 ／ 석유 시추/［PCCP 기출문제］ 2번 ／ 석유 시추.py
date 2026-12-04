import sys

sys.setrecursionlimit(10**6)

def solution(land):
    n, m = len(land), len(land[0])
    oils = [0] * m
    visited = [[False] * m for _ in range(n)]
    steps = ((1, 0), (0, 1), (-1, 0), (0, -1))
    
    def dfs(x, y, target_set):
        oil = 1
        target_set.add(y)
        
        for dx, dy in steps:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m and land[nx][ny] and not visited[nx][ny]:
                visited[nx][ny] = True
                oil += dfs(nx, ny, target_set)
        return oil
    
    for i in range(n):
        for j in range(m):
            if not land[i][j] or visited[i][j]:
                continue
                
            stack = [(i, j)]
            visited[i][j] = True
            oil = 0
            columns = set()
            
            while stack:
                x, y = stack.pop()
                oil += 1
                columns.add(y)
                for dx, dy in steps:
                    nx, ny = x + dx, y + dy
                    if (
                        0 <= nx < n and 0 <= ny < m
                        and land[nx][ny]
                        and not visited[nx][ny]
                    ):
                        visited[nx][ny] = True
                        stack.append((nx, ny))
                
            for c in columns:
                oils[c] += oil
    
    return max(oils)
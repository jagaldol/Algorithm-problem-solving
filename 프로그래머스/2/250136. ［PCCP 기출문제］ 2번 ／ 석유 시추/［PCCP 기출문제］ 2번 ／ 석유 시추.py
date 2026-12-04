import sys

sys.setrecursionlimit(10**6)

def solution(land):
    n = len(land)
    m = len(land[0])
    
    oils = [0] * m
    
    steps = ((1, 0), (0, 1), (-1, 0), (0, -1))
    
    visited = [[False for _ in range(m)] for _ in range(n)]
    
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
            if land[i][j] and not visited[i][j]:
                visited[i][j] = True
                target_set = set([j])
                oil = dfs(i, j, target_set)
                for target in target_set:
                    oils[target] += oil
    
    return max(oils)
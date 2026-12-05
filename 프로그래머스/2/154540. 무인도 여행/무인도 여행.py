def solution(maps):
    n, m = len(maps), len(maps[0])
    visited = [[False] * m for _ in range(n)]
    answer = []
    
    steps = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    for i in range(n):
        for j in range(m):
            if maps[i][j] == 'X' or visited[i][j]:
                continue
            visited[i][j] = True
            stack = [(i, j)]
            food = 0
            
            while stack:
                x, y = stack.pop()
                food += int(maps[x][y])
                for dx, dy in steps:
                    nx, ny = x + dx, y + dy
                    if (
                        0 <= nx < n and 0 <= ny < m
                        and not visited[nx][ny] and maps[nx][ny] != 'X'
                    ):
                        visited[nx][ny] = True
                        stack.append((nx, ny))
                        
            answer.append(food)
                
            
    return sorted(answer) if answer else [-1]
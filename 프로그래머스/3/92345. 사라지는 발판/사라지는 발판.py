def solution(board, aloc, bloc):
    n, m = len(board), len(board[0])
    steps = ((1, 0), (0, 1), (-1, 0), (0, -1))
    
    def dfs(r, c, other_r, other_c):
        if board[r][c] == 0:
            return False, 0
    
        win_moves = []
        lose_moves = []
        
        for dr, dc in steps:
            nr, nc = r + dr, c + dc
            
            if (
                not(0 <= nr < n and 0 <= nc < m)
                or board[nr][nc] == 0
            ):
                continue
            
            board[r][c] = 0
            other_wins, moves = dfs(other_r, other_c, nr, nc)
            board[r][c] = 1
            
            if other_wins:
                lose_moves.append(moves + 1)
            else:
                win_moves.append(moves + 1)
        
        if win_moves:
            return True, min(win_moves)
        
        return False, max(lose_moves, default=0)
    
    _, answer = dfs(*aloc, *bloc)
    return answer
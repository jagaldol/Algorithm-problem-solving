import heapq

def solution(board):
    n = len(board)
    steps = ((0, 1), (1, 0), (0, -1), (-1, 0))
    dist = [
        [[float('inf')] * 4 for _ in range(n)]
        for _ in range(n)
    ]

    # 첫 이동에는 코너 비용이 없도록 오른쪽·아래 방향으로 시작
    dist[0][0][0] = 0
    dist[0][0][1] = 0
    pq = [(0, 0, 0, 0), (0, 0, 0, 1)]

    while pq:
        total, r, c, direction = heapq.heappop(pq)

        if total > dist[r][c][direction]:
            continue

        if r == n - 1 and c == n - 1:
            return total

        for next_direction, (dr, dc) in enumerate(steps):
            nr, nc = r + dr, c + dc

            if not (0 <= nr < n and 0 <= nc < n):
                continue
            if board[nr][nc] == 1:
                continue

            new_cost = total + (
                100 if direction == next_direction else 600
            )

            if new_cost < dist[nr][nc][next_direction]:
                dist[nr][nc][next_direction] = new_cost
                heapq.heappush(
                    pq, (new_cost, nr, nc, next_direction)
                )

    return -1
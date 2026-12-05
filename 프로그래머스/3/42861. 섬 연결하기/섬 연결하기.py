import heapq

def solution(n, costs):
    answer = 0
    adj = [[] for _ in range(n)]
    for a, b, c in costs:
        adj[a].append((b, c))
        adj[b].append((a, c))
    
    
    visited = [False] * n
    pq = [(0, 1)]
    
    while pq:
        cost, city = heapq.heappop(pq)
        if visited[city]:
            continue
        answer += cost
        visited[city] = True
        for neighbor, c in adj[city]:
            heapq.heappush(pq, (c, neighbor))
    
        
    return answer
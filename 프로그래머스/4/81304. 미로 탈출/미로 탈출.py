import heapq

def solution(n, start, end, roads, traps):
    adj = [[] for _ in range(n + 1)]
    for p, q, s in roads:
        adj[p].append((q, s, False))
        adj[q].append((p, s, True))
        
    trap_bit = [0] * (n + 1)
    for i, node in enumerate(traps):
        trap_bit[node] = 1 << i
    
    
    dist = [[float('inf')] * (n + 1) for _ in range(1 << len(traps))]
    dist[0][start] = 0
    pq = [(0, start, 0)]
    
    while pq:
        total, node, mask = heapq.heappop(pq)
        if dist[mask][node] < total:
            continue
        
        if node == end:
            return total
        
        node_active = bool(mask & trap_bit[node])
        
        for next_node, cost, reversed_edge in adj[node]:
            next_active = bool(mask & trap_bit[next_node])
            reversed_now = node_active ^ next_active
            
            if reversed_edge != reversed_now:
                continue
            
            new_cost = total + cost
            new_mask = mask ^ trap_bit[next_node]
            
            if new_cost < dist[new_mask][next_node]:
                dist[new_mask][next_node] = new_cost
                heapq.heappush(pq, (new_cost, next_node, new_mask))
    
    return -1
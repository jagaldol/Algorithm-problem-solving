def solution(n, costs):
    parents = list(range(n))
    size = [1] * n
    
    def find(x):
        while x != parents[x]:
            parents[x] = parents[parents[x]]
            x = parents[x]
        return x
        
    answer = 0
    connected = 0
    
    for a, b, cost in sorted(costs, key=lambda edge: edge[2]):
        root_a, root_b = find(a), find(b)
        
        if root_a == root_b:
            continue
        
        if size[root_a] < size[root_b]:
            root_a, root_b = root_b, root_a
        
        parents[root_b] = parents[root_a]
        size[root_a] += size[root_b]
        
        answer += cost
        connected += 1
        
        if connected == n - 1:
            break
    
    return answer
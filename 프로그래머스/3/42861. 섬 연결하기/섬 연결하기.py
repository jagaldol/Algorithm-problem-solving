def solution(n, costs):
    parents = list(range(n))
    
    def find(x):
        while x != parents[x]:
            x = parents[x]
        return x
        
    
    answer = 0
    
    for a, b, cost in sorted(costs, key=lambda edge: edge[2]):
        root_a, root_b = find(a), find(b)
        
        if root_a == root_b:
            continue
        
        parents[root_b] = parents[root_a]
        answer += cost
    
    return answer
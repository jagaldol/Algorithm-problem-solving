def solution(prices):
    n = len(prices)
    answer = [0] * n
    
    stack = []
    
    for idx, price in enumerate(prices):
        while stack and prices[stack[-1]] > price:
            prev = stack.pop()
            answer[prev] = idx - prev
        
        stack.append(idx)
    
    for idx in stack:
        answer[idx] = n - idx - 1

    return answer
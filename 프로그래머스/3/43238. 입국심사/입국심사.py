def solution(n, times):
    left, right = 0, min(times) * n
    
    while left < right:
        mid = (left + right) // 2
        if sum(mid // time for time in times) < n:
            left = mid + 1
        else:
            right = mid
    
    return right
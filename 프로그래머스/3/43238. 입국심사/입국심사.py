def solution(n, times):
    left, right = 0, min(times) * n
    answer = right
    
    while left <= right:
        mid = (left + right) // 2
        if sum(mid // time for time in times) < n:
            left = mid + 1
        else:
            right = mid - 1
            answer = mid

    return answer
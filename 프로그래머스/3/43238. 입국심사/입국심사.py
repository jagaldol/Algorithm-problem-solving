def solution(n, times):
    left = 0

    # 가장 빠른 심사관 혼자 전부 처리하는 시간
    right = min(times) * n

    while left < right:
        mid = (left + right) // 2

        # mid분 동안 각 심사관이 처리할 수 있는 인원 합
        count = sum(mid // time for time in times)

        if count >= n:
            # 가능하면 더 짧은 시간을 시도
            right = mid
        else:
            # 불가능하면 시간을 늘림
            left = mid + 1

    return left
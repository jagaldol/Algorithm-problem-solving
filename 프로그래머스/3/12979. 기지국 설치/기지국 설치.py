def solution(n, stations, w):
    covered = 0
    answer = 0
    width = 2 * w + 1
    
    for station in stations:
        gap = max(station - w - 1 - covered, 0)
        answer += (gap + width - 1) // width
        covered = station + w
    
    gap = max(n - covered, 0)
    answer += (gap + width - 1) // width
    return answer
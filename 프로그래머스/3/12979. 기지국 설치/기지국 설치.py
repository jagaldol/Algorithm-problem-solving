from math import ceil

def solution(n, stations, w):
    covered = 0
    answer = 0
    
    for station in stations:
        answer += max(ceil((station - w - 1 - covered) / (w * 2 + 1)), 0)
        covered = station + w
    
    answer += max(ceil((n - covered) / (w * 2 + 1)), 0)
    return answer
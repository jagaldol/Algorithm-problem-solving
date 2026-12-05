import heapq

def solution(jobs):
    n = len(jobs)
    jobs = sorted(((s, t, i) for i, (s, t) in enumerate(jobs)), key=lambda x: -x[0])
    pq = []
    time = 0
    total = 0
    
    while True:
        while jobs and jobs[-1][0] <= time:
            start, duration, idx = jobs.pop()
            heapq.heappush(pq, (duration, start, idx))
        
        if pq:
            duration, start, idx = heapq.heappop(pq)
            time += duration
            total += time - start
        elif jobs:
            time = jobs[-1][0]
        else:
            break
        
    
    return total // n
import heapq

def solution(book_time):
    def text2time(text):
        HH, MM = map(int, text.split(":"))
        return HH * 60 + MM
    
    answer = 0
    pq = []
    
    for s, e in book_time:
        start = text2time(s)
        end = text2time(e)
        heapq.heappush(pq, (start, True))
        heapq.heappush(pq, (end + 10, False))
    
    room = 0
    while pq:
        time, checkin = heapq.heappop(pq)
        if checkin:
            room += 1
            answer = max(answer, room)
        else:
            room -= 1
        
    return answer
import heapq

def solution(book_time):
    def text2time(text):
        HH, MM = map(int, text.split(":"))
        return HH * 60 + MM
    
    events = []
    
    for s, e in book_time:
        events.append((text2time(s), 1))
        events.append((text2time(e) + 10, -1))
        
    events.sort()
    
    room = 0
    answer = 0
    
    for time, delta in events:
        room += delta
        answer = max(answer, room)
        
    return answer
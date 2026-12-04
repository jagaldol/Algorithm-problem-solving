from collections import Counter

def solution(str1, str2):
    
    def make_counter(text):
        text = text.lower()
        return Counter(
            text[i:i+2]
            for i in range(len(text) - 1)
            if 'a' <= text[i] <= 'z' and 'a' <= text[i + 1] <= 'z'
        )
        
    c1 = make_counter(str1)
    c2 = make_counter(str2)
    
    intersection = sum((c1 & c2).values())
    union = sum((c1 | c2).values())
    
    return intersection * 65536 // union if union else 65536
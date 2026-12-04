from collections import defaultdict

def solution(str1, str2):
    print()
    lstr1 = str1.lower()
    lstr2 = str2.lower()
    
    set1 = defaultdict(int)
    set2 = defaultdict(int)
    
    
    for i in range(len(lstr1) - 1):
        if 'a' <= lstr1[i] <= 'z' and 'a' <= lstr1[i + 1] <= 'z':
            set1[lstr1[i] + lstr1[i + 1]] += 1
            
    for i in range(len(lstr2) - 1):
        if 'a' <= lstr2[i] <= 'z' and 'a' <= lstr2[i + 1] <= 'z':
            set2[lstr2[i] + lstr2[i + 1]] += 1
    
    if not set1 and not set2:
        return 65536
    
    union = defaultdict(int)
    intersection = defaultdict(int)
    
    for k, v in set1.items():
        union[k] = max(union[k], v)
    for k, v in set2.items():
        union[k] = max(union[k], v)
        
    for k, v in set1.items():
        if set2[k]:
            intersection[k] = min(v, set2[k])
    
    return sum(v for v in intersection.values()) * 65536 // sum(v for v in union.values())
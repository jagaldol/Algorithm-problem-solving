def solution(gems):
    total = len(set(gems))
    counts = {}
    left = 0
    best_left, best_right = 0, len(gems) - 1
    
    for right, gem in enumerate(gems):
        counts[gem] = counts.get(gem, 0) + 1
        
        while len(counts) == total:
            if right - left < best_right - best_left:
                best_left, best_right = left, right
            
            removed = gems[left]
            counts[removed] -= 1
            if counts[removed] == 0:
                del counts[removed]
            
            left += 1
    return [best_left + 1, best_right + 1]
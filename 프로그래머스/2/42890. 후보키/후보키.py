def solution(relation):
    n, m = len(relation), len(relation[0])
    answers = []
    
    for mask in range(1, 1 << m):
        if any(key & mask == key for key in answers):
            continue
        
        columns = [col for col in range(m) if mask & (1 << col)]
        
        rows = {
            tuple(row[col] for col in columns)
            for row in relation
        }
        
        if len(rows) == n:
            answers.append(mask)
    
    return len(answers)
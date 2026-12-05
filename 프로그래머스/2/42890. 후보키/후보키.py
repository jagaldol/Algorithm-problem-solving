from collections import Counter

def solution(relation):
    n, m = len(relation), len(relation[0])
    
    
    answers = []
    
    for mask in range(1, 1 << m):
        if sum(answer & mask == answer for answer in answers):
            continue
        columns = []
        bit = 0
        while 1 << bit <= mask:
            if 1 << bit & mask == 1 << bit:
                columns.append(bit)
            bit += 1
        if Counter(
            [tuple(data[col] for col in columns) for data in relation]
        ).most_common(1)[0][1] == 1:
            answers.append(mask)
            
        
    
    
    return len(answers)
def solution(today, terms, privacies):
    year, month, day = map(int, today.split("."))
    month += year * 12
    
    term_map = {}
    for term in terms:
        term_type, period = term.split()
        term_map[term_type] = int(period)
    
    answer = []
    
    for idx, privacy in enumerate(privacies, start=1):
        date_str, term = privacy.split()
        y, m, d = map(int, date_str.split("."))
        m += 12 * y + term_map[term]
        d -= 1
        if m < month or (m == month and d < day):
            print(m, month)
            print(privacy)
            answer.append(idx)
        
    return answer
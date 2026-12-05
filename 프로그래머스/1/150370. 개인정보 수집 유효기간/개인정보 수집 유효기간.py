def solution(today, terms, privacies):
    def to_days(date):
        year, month, day = map(int, date.split("."))
        return (year * 12 + month - 1) * 28 + day - 1
    
    today = to_days(today)
    term_map = {}
    
    for term in terms:
        kind, months = term.split()
        term_map[kind] = int(months) * 28
    
    answer = []
    
    for idx, privacy in enumerate(privacies, start=1):
        date, kind = privacy.split()
        expires = to_days(date) + term_map[kind]
        if expires <= today:
            answer.append(idx)
        
    return answer
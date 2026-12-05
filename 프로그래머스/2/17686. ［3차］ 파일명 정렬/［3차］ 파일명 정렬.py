def solution(files):
    collections = []
    for idx, file in enumerate(files):
        head = ''
        number = ''
        is_number = False
        for c in file:
            if '0' <= c <= '9':
                is_number = True
                number += c
            elif not is_number:
                head += c
            else:
                break
        collections.append((head.lower(), int(number), idx, file))
        
    return [file for _, _, _, file in sorted(collections)]
import re

def solution(files):
    def sort_key(file):
        head, number = re.match(r'(\D+)(\d+)', file).groups()
        return head.lower(), int(number)
    
    return sorted(files, key=sort_key)
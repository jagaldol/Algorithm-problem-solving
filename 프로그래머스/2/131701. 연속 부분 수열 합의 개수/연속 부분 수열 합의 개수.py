def solution(elements):
    n = len(elements)
    doubled = elements * 2
    sums = set()

    for start in range(n):
        total = 0
        for offset in range(n):
            total += doubled[start + offset]
            sums.add(total)

    return len(sums)
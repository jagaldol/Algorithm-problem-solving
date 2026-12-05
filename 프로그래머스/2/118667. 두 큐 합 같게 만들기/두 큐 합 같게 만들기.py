from collections import deque

def solution(queue1, queue2):
    sum1, sum2 = sum(queue1), sum(queue2)
    total = sum1 + sum2

    if total % 2:
        return -1

    target = total // 2
    limit = 2 * (len(queue1) + len(queue2))

    q1, q2 = deque(queue1), deque(queue2)

    for count in range(limit):
        if sum1 == target:
            return count

        if sum1 > target:
            value = q1.popleft()
            q2.append(value)
            sum1 -= value
        else:
            value = q2.popleft()
            q1.append(value)
            sum1 += value

    return -1
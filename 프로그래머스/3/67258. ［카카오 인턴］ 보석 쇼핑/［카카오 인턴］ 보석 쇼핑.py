def solution(gems):
    n = len(gems)
    cart = {}
    left = right = 0
    
    a, b = 0 , 0
    kinds = 0
    
    for i, gem in enumerate(gems):
        if gem not in cart:
            right = i
        cart[gem] = i
        
        while cart[gems[left]] > left:
            right = max(right, cart[gems[left]])
            left += 1
        
        if len(cart) > kinds or right - left < b - a:
            kinds = len(cart)
            a, b = left, right
    
    return a + 1, b + 1
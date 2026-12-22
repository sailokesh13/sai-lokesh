for n in range(1, 1001):
    temp = n
    total = 0
    while temp > 0:
        d = temp % 10
        total = total + d * d * d
        temp = temp // 10
        if total == n:
            print(n)
def good_subarrays(a):
    n = len(a)
    count = 0
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += a[j]
            length = j - i + 1
            if s % length == 0:
                count += 1
    return count
def min_operations(a):
    a.sort()
    n = len(a)
    median = a[n // 2]   
    ops = sum(abs(x - median) for x in a)
    return ops


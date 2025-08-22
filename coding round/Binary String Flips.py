def min_flips(s):
    n = len(s)
    flips_pattern1 = 0 
    flips_pattern2 = 0  

    for i in range(n):
        expected1 = str(i % 2)       
        expected2 = str((i + 1) % 2) 
        if s[i] != expected1:
            flips_pattern1 += 1
        if s[i] != expected2:
            flips_pattern2 += 1

    return min(flips_pattern1, flips_pattern2)
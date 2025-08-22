from collections import Counter

def nice_pairs(a, k):
    freq = Counter([x % k for x in a])
    count = 0


    count += freq[0] * (freq[0] - 1) // 2


    for r in range(1, (k // 2) + 1):
        if r == k - r: 
            count += freq[r] * (freq[r] - 1) // 2
        else:
            count += freq[r] * freq[k - r]

    return count


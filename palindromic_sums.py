"""
BIO Problem: Palindromic Sums
Given n, express it as the sum of up to three palindromic numbers.
"""

import time

start = time.time()

palindromes = []
twosum = set()

n = int(input())

# Build all palindromes up to 1,000,000
for x in range(0, 1000000):
    if str(x)[::-1] == str(x):
        palindromes.append(x)

# Precompute all pairwise palindrome sums for fast lookup
for x in palindromes:
    for y in palindromes:
        twosum.add(x + y)

# Find the largest palindrome 'last' such that n - last is a sum of two palindromes
for number in palindromes:
    if n - number in twosum:
        last = number
        numb = n - number
        break

# Decompose numb into two palindromes
for pal in palindromes:
    if numb - pal in palindromes:
        if last == 0:
            if pal == 0:
                print(n)
            else:
                print(pal, numb - pal)
        else:
            print(last, pal, numb - pal)
        break

end = time.time()
print(end - start)

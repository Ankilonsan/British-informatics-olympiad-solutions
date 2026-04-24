"""
BIO Problem: Integer Strings
The "integer string" starting at n is the concatenation of n, n+1, n+2, ...
Given n and i, find the digit at 1-indexed position i in that string.
"""

n = int(input())
i = int(input())

lengthN = len(str(n))

# How many numbers of the current digit-length remain, and how many digits they contribute
numberLeft = 10 ** lengthN - n
digitsLeft = lengthN * numberLeft


def find_digit():
    global lengthN, i, digitsLeft, numberLeft

    # If position i is beyond numbers of the current digit-length, skip ahead
    if digitsLeft < i:
        i -= digitsLeft
        lengthN += 1
        numberLeft = 9 * 10 ** (lengthN - 1)
        digitsLeft = lengthN * numberLeft
        return find_digit()

    # Which number within this digit-length group, and which digit within it
    numnumber = i // lengthN
    digitnumber = i % lengthN
    answer = 10 ** (lengthN - 1) - 1 + numnumber
    return str(answer)[digitnumber - 1]


print(find_digit())

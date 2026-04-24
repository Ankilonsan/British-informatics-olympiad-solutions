# BIO Solutions

My solutions to a few problems from the British Informatics Olympiad. I wrote these locally and uploaded them here.

The BIO is a UK computing competition for school students, problems are basically algorithmic challenges where you read input and print an answer.

## Problems

### Palindromic Sums
Given a number n, express it as a sum of up to 3 palindromes. The approach is to precompute all palindromes under 1M then use a set to check if the remaining sum can be made from two of them.

Run: `python palindromic_sums.py` then type a number

---

### Integer Strings
You concatenate all integers starting from n into one big string (like "123456789101112..."). Given a position i, find the digit at that position. Basically just some maths to figure out which number you're in and which digit within it.

Run: `python integer_strings.py` then type n, then i

---

### Short Fuse
Given 2 fuses of different lengths, how many distinct time durations can you measure by lighting them from one or both ends? Output is just the count.

Run: `python short_fuse.py` then type the number of fuses, then their lengths

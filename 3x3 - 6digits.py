"""
This program is designed for transform a ordered (not sorted) 1~9
number sequence to a unique number.
"""

from math import factorial;

original = input("Original ordered 1~9:\n")
# original = original[:8]

Lehmer_code = []
for i in range(9):
     count = 0
     for j in range(i+1, len(original)):
          if int(original[j]) < int(original[i]) :
               count += 1
     Lehmer_code.append(count)

num = 0
for i in range(9):
     num += factorial(8 - i) * Lehmer_code[i]

print("The transformed result:\n" + num)
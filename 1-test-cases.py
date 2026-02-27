import sys
import math
import string
# Read number of test cases from stdin.
test_line = sys.stdin.readline().rstrip() # default is a string
t = int(test_line)
print("Number of test cases: ", t)

for i in range(t):
     # Read the next line from standard input.
    # Each test case is assumed to contain two integers separated by whitespace.

    # Split the line into separate string tokens.

    # Convert string tokens into integers using map().
    # map() is lazy, meaning conversion happens during iteration.

    # Compute the required outputs.
    # compute the total of both numbers added together
    # compute the product of both numbers
    
    # print result
    
    line = sys.stdin.readline().rstrip()
    a, b = map(int, line.split())
    print(a + b, a * b)
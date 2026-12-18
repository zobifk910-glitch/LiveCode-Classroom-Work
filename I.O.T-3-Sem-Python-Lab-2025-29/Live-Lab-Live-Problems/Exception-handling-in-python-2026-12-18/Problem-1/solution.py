# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 1 (Safe Division (ZeroDivisionError))
# Score: 1/1 (4/4 Test Cases Passed)
# Synced: Friday, December 18, 2026 at 9:43 AM

a=int(input("enter the first no."))
b=int(input("enter the second no."))
try:
    print(a/b)
    if b==0:
        raise ZeroDivisionError
    else :
        result =a/b
    print("result",result)   
except ZeroDivisionError:
    print("cannot divide by zero")


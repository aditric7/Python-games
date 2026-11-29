def sum_of_Digits(n):
    if n==0:
        return 0
    else:
        r=n%10
        n=n//10
        return r+sum_of_Digits(n)
print (sum_of_Digits(1234))
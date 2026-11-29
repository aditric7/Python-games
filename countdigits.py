def count_Digits(n,acc=0):
    if n==0:
        return acc
    else:
        r=n%10
        return count_Digits(n//10,acc+1)
    
print (count_Digits(1234))

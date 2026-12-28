# Find GCD between 3 numbers 

def gcd(a,b,c):
    if a<b and a<c:
        small=a
    elif b<c:
        small=b
    else:
        small=c
    gcd=1
    for i in range(1,small+1):
        if a%i==0 and b%i==0 and c%i==0:
            gcd=i
    print(gcd)

gcd(5,6,7)
# You are building a cart page for your website. The website sells (10 marks)
# Mug - M - 500 INR Per piece
# Jeans - J - 3000 INR Per piece
# T shirt - T - 1500 INR Per piece
# Pen - P - 10 INR Per piece

# You need to calculate the total price of the cart based on the sample Input and output as items
# are added on the cart
# Sample Input [“M 3”, “J 1”, “T 2”]
# Output
# 7500 INR

# Explanation
# Sample Input
# The first line indicates the number of lines of the input
# The next time indicates the items and space with price
# M is Mug, J is Jeans, T is for T shirt, P is for Pen
# Sample Output
# 3 Mugs is 1500
# 1 Jeans is 3000
# 2 T shirt is 3000

def cart(arr):
    res=0
    sum=0
    for i in range(len(arr)):
        x=arr[i].split()
        if x[0]=='M':
            res=500*int(x[1])
        if x[0]=='J':
            res=3000*int(x[1])
        if x[0]=='T':
            res=1500*int(x[1])
        if x[0]=='P':
            res=10*int(x[1])
        sum=sum+res
    return(sum)
arr= ['M 3', 'J 1', 'T 2']
total = cart(arr)
print(total)                   
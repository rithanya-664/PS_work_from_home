# Binary search: print the number of comparisons in descending order 

def binary_search(arr,target):
    left=0
    right=len(arr)-1
    comparisons=0
    position=-1
    while left<=right:
        mid=(left+right)//2
        comparisons=comparisons+1
        if arr[mid]==target:
            position=mid
            break
        elif arr[mid]<target:
            right=mid-1
        else:
            left=mid+1

    print("Position:",position)
    print("Comparisons:", comparisons)            

binary_search([70, 60, 50, 40, 30, 20, 10], 40)  
binary_search([70, 60, 50, 40, 30, 20, 10], 70)
binary_search([45, 35, 25, 15, 5], 5)
binary_search([16, 14, 12, 10, 8, 6, 4, 2], 12)
binary_search([16, 14, 12, 10, 8, 6, 4, 2], 17)
binary_search([16, 14, 12, 10, 8, 6, 4, 2], 1)
binary_search([20, 10, 0, -10, -20], -10)                
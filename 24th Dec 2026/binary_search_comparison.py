# Implement Binary search and print the number of comparisons done to find the element.
# Assume you start the comparison from the middle element. (10 Marks)

def binary_search(arr,target):
    left=0
    right=len(arr)-1
    count=0
    position = -1
    while(left<=right):
        mid=(left+right)//2
        count=count+1
        if arr[mid]==target:
            position=mid
            break
        elif arr[mid]<target:
            left=mid+1
        else:
            right=mid-1
    print("Position:",position)
    print("Comparisons:",count)

binary_search([], 10)
binary_search([10], 10)
binary_search([10, 20, 30, 40, 50], 30)
binary_search([10, 20, 30, 40], 10)
binary_search([2, 4, 6, 8, 10, 12, 14, 16], 1)
binary_search([2, 4, 6, 8, 10, 12, 14, 16], 20)
binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 15)             

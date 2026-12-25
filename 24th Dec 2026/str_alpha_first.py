# Given an array of strings,
# find the string that comes first alphabetically without using any library functions.

def alphabet(list):
    min=list[0]
    for i in range(len(list)):
        if list[i]<min:
            min=list[i]
    print(min)        
alphabet(["banana","apple","cat","ant"])
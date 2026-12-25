# Given an array of strings,
# find the string that comes first alphabetically without using any library functions.

def alphabet(list):
    if list==[]:
        return("no word")
    else:
        min=list[0]
        for i in range(len(list)):
            if list[i]<min:
                min=list[i]
        return min        
print(alphabet(["banana","apple","cat","ant"]))
print(alphabet([]))
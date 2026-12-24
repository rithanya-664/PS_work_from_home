# Given an array of strings,
# find the string that comes first alphabetically without using any library functions.

def strings(words):
    letters = "a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p,q,r,s,t,u,v,w,x,y,z"
    word=""
    for i in range(len(words)):
        if words[i][0]==words[i]:
            word=words[i]
            break
    print(word)    

#did not complete yet 
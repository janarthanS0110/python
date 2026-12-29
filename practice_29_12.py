#Permutation in string explian
s1 = "ab"
s2 = "eidbaooo"

subs = ""
count = 0
k = len(s1)

for i in s2:
    if i in s1:
        subs += i
        count += 1
    else:
        subs = ""
        count = 0

    if count == k:
        if sorted(subs) == sorted(s1):
            print(True)
            break
        else:
            subs = subs[1:]
            count -= 1
else:
    print(False)


#--------------------------------------------------------
#higest value in sub array k = 2

a=[1,2,1,2,3]
k=2
s=0
mx=0
a1=[]
for r in a:
    s+=r
    a1.append(r)
    if len(a1)==k:
        mx=max(mx,s)
        s=s-a1[0]
        a1.pop(0)       
print(mx)
#---------------------------------------------
#Subarrays with exactly K distinct integers k =2
a = [1,2,1,2,3,1]
k = 2
count = 0
for i in range(len(a)):
    a1 = []

    for j in range(i,len(a)):
        a1.append(a[j])

        if len(set(a1)) == k:
            count += 1
print(count)
            
        

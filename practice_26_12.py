#Average of every subarray of size K
a=[1,3,2,6,4,1]
k=3
left=0
x=[]
b=[]
temp=0

for right in range(len(a)):
    temp+=a[right]
    x.append(a[right])
    if len(x)==k:
        b.append(temp/k)
        temp=temp-a[left]
        x.remove(x[0])
        left+=1
print(b)

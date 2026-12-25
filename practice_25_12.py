#maximum sum of a subarray of size k = 3
nums = [2, 1, 5, 1, 3, 2]
k=3
left=0
maxi=0
add=0
for right in range(len(nums)):
    add+=nums[right]
    if right-left+1 == k:
        maxi = max(maxi,add)
        add -= nums[left]
        left+=1
print(maxi)
        
#------------------------------------------
s = "eceba"
k=2
sub=""
length=0
result="" 
left=0
for right in range(len(s)):
    sub+=s[right]
    while len(set(sub)) > 2:
        sub=sub[1:]
        left+=1
    if len(sub)>length:
        length=len(sub)
        result=sub
print(length)
print(result)
#--------------------------------------------
a = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
x = []
y = []

for right in range(len(a)):
    x.append(a[right])

    if len(x) == k:
        y.append(max(x))
        x.remove(x[0])

print(y)

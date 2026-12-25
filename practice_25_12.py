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
        

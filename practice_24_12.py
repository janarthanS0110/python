#Find the K Most Frequent Elements
nums = [1, 1, 1, 2, 2, 3, 3, 3, 3, 4]
data = {}

k = int(input("Enter k value: "))

for i in nums:
    data[i] = data.get(i, 0) + 1

y = dict(sorted(data.items(), key=lambda x: x[1], reverse=True))

result = []

for index, (i, j) in enumerate(y.items()):
    if index < k:
        result.append(i)

print(result)

#----------------------------------------------------------

s = "abcabcbb"

substring = ""
left = 0
maximum = 0
result = ""

for right in range(len(s)):

    while s[right] in substring:
        substring = substring[1:]
        left += 1

    substring += s[right]

    if len(substring) > maximum:
        maximum = len(substring)
        result = substring

print(result)
print("Length:", maximum)

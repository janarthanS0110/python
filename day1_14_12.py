#1 to 8 topics coverd by solving this problem

#1. Prime Number

num = int(input("Enter a number: "))

count = 0

if num > 1:
    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

if count == 2:
    print("Prime")
else:
    print("Not Prime")

#-------------------------------------------------------------------
#2. Reverse a String Using While Loop
  
a = "python"
b = ""
i = len(a) - 1

while i >= 0:
    b += a[i]
    i -= 1

print(b)
#---------------------------------------------------------------
#3. Anagram Checker

a = "aabb"
b = "bbaa"

if len(a) != len(b):
    print("Not Anagram")
else:
    count = 0

    for i in a:
        if a.count(i) == b.count(i):
            count += 1

    if count == len(a):
        print("Anagram")
    else:
        print("Not Anagram")
#---------------------------------------------------------------
#4. Second Most Frequent Character
a = "aabbbccccd"
b = {}

for i in a:
    if i not in b:
        b[i] = 1
    else:
        b[i] += 1

first = 0
second = 0
first_char = ""
second_char = ""

for i, j in b.items():

    if j > first:
        second = first
        second_char = first_char

        first = j
        first_char = i

    elif j > second:
        second = j
        second_char = i

print(second_char, "=", second)
#----------------------------------------------------------------
#5. Sorting Without sort()
a = [50, 10, 40, 20, 30]

for i in range(len(a)):
    for j in range(i + 1, len(a)):

        if a[i] > a[j]:
            a[i], a[j] = a[j], a[i]

print(a)
#----------------------------------------------------------------
#6. Find All Pairs With a Given Sum

a = "aabbbccccdddde"
b = {}

# Count character frequency
for i in a:
    if i not in b:
        b[i] = 1
    else:
        b[i] += 1

first = 0
second = 0

# Find highest and second-highest frequencies
for i, j in b.items():
    if j > first:
        second = first
        first = j

    elif j < first and j > second:
        second = j

# Print all characters with second-highest frequency
for i, j in b.items():
    if j == second:
        print(i, "=", j)
#--------------------------------------------------------------
#7. Find All Pairs With a Given Sum

a = [2, 4, 3, 5, 7, 8, 1, 9]
target = 10

for i in range(len(a)):
    for j in range(i + 1, len(a)):

        if a[i] + a[j] == target:
            print(a[i], a[j])
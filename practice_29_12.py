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

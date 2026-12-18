#Merge dictionaries Merge two dictionaries. If a key occurs in both, add their values.

a = {"a": 10, "b": 23}
b = {"a": 5, "c": 23}
c = {}
for i, j in a.items():
    for x, y in b.items():
        if i == x:
            c[i] = j + y
    if i not in b:
        c[i] = j
for x, y in b.items():
    if x not in a:
        c[x] = y
print(c)
#Built-in functions on lists
marks = [78, 92, 65, 88]

print(len(marks))          # 4
print(sum(marks))          # 323
print(min(marks))          # 65
print(max(marks))          # 92
print(sum(marks) / len(marks))   # 80.75  (average)
print(sorted(marks))                 # [65, 78, 88, 92]
print(sorted(marks, reverse=True))   # [92, 88, 78, 65]
print(marks)       

#-------------------------------------------------------------
# enumerate()
names = ["Ravi", "Anu", "Kumar"]

for i, name in enumerate(names):
    print(i, name)
# 0 Ravi
# 1 Anu
# 2 Kumar

for i, name in enumerate(names, start=1):
    print(f"{i}. {name}")
# 1. Ravi
# 2. Anu
# 3. Kumar
# --------------------------------------------------------------
# zip
names = ["Ravi", "Anu", "Kumar"]
marks = [85, 92, 78]

for n, m in zip(names, marks):
    print(n, m)

print(list(zip(names, marks)))
# [('Ravi', 85), ('Anu', 92), ('Kumar', 78)]

print(dict(zip(names, marks)))
# {'Ravi': 85, 'Anu': 92, 'Kumar': 78}
# -----------------------------------------------------------                  # original unchanged
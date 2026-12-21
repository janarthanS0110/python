#word frequency
sentence = "python is easy and python is powerful"
freq = {}

for word in sentence.split():
    freq[word] = freq.get(word, 0) + 1

print(freq)
# {'python': 2, 'is': 2, 'easy': 1, 'and': 1, 'powerful': 1}

top = max(freq, key=freq.get)
print("Most common:", top)    # python
#------------------------------------------------------------
#inventory
inventory = {"apple": 10, "banana": 3, "mango": 7}

inventory["banana"] += 5            # restock
inventory["grape"] = 4              # new item
inventory.pop("mango")              # sold out and removed

for item, qty in inventory.items():
    status = "LOW STOCK" if qty < 5 else "OK"
    print(f"{item}: {qty} ({status})")
    #---------------------------------------------------------
    #nested dict
    students = {
    "101": {"name": "Ravi", "marks": 85},
    "102": {"name": "Anu", "marks": 92},
    "103": {"name": "Kumar", "marks": 48},
}

for roll, info in students.items():
    result = "Pass" if info["marks"] >= 50 else "Fail"
    print(roll, info["name"], info["marks"], result)

print(students["102"]["name"])                    # Anu
print(students.get("999", {}).get("name", "N/A")) # N/A  (safe nested access)
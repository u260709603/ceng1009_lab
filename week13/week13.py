# ages = {"Ayşe": 20, "Fatma": 19, "Ali": 23, "Can": 30}
#
# for name in ages.keys():
#     print(name)
#
# for age in ages.values():
#     print(age)
#
# for key, value in ages.items():
#     print(key, value)
#
# print(ages["Ayşe"])
# ages["İsmail"] = 40
# print(ages["İsmail"])
# print(ages.get("İsmail"))
# print(ages)
#
# del ages["Fatma"]
# print(ages)
#
# print("Fatma" in ages)
#
# fruits = ["elma", "armut", "elma", "cilek", "kivi", "muz", "elma"]
#
# counts = {}
# for fruit in fruits:
#     if fruit in counts:
#         counts[fruit] += 1
#     else:
#         counts[fruit]= 1
#
# print(counts)



# Example 1
#
# def letterTable(text):
#     alphabet = "abcdefghijklmnoprstuvwxyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] +=1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
#
# sentence = input("Enter a sentence: ")
#
# letterTable(sentence)



# Example 2

# def add_fruit(inventory, fruit, quantity = 0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory, "strawberries", 10)
# print(new_inventory)
#
# print("strawberries" in new_inventory)
# print("apples" in new_inventory)
# add_fruit(new_inventory, "strawberries", 5)
# print(new_inventory)
#
# print(new_inventory["strawberries"])



# Example 3

# def translator(sentence):
#     pirate = {"sir": "matey", "hotel":
#         "fleabag inn", "student": "swabbie",
#         "boy": "matey", "madam": "proud beauty",
#         "professor": "foul blaggart",
#         "hello": "avast", "students": "swabbies"}
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
#
# print(translator("hello there students"))



# Example 4

grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
 "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}

def average(scores):
    total = 0
    for score in scores:
        total  += score
    return total / len(scores)

def getGrade(mark):
    if mark>=80:
        return "A"
    elif mark >=80:
        return "B"
    elif mark >=70:
        return "C"
    elif mark >=60:
        return "D"
    else:
        return "F"

def topStudent(grades):
    best = None
    for name in grades:
        if best == None or average(grades[name]) >  average(grades[best]):
            best = name
    return best

def reportCard(grades):
    for name in grades:
        avg = average(grades[name])
        print(name, round(avg, 1), getGrade(avg))

reportCard(grades)
print("Best grade: ", topStudent(grades))
# Example 1

# def divide(a,b):
#     try:
#         print("Başlıyor")
#         result = a / b
#         print("Result", result)
#     except ZeroDivisionError:
#         print("Division by zero")
#     print("Program finished")
#
# divide(10,4)
# divide(10,0)



# Example 2

# def readposint():
#     while True:
#         text = input("Enter a positive integer: ")
#         try:
#             n = int(text)
#             if n > 0:
#                 return n
#             else:
#                 print("This number is not positive.")
#         except ValueError:
#             print(text, "is not an integer.")
#
#
# number = readposint()
# print("Your number is", number)



# Example 3

# def calculate(text):
#     parts = text.split()
#     if len(parts) != 3:
#         return "Wrong expression"
#     op = parts[1]
#     try:
#         a = float(parts[0])
#         b = float(parts[2])
#         if op == "+":
#             result = a + b
#         elif op == "-":
#             result = a - b
#         elif op == "*":
#             result = a * b
#         elif op == "/":
#             result = a / b
#         else:
#             return "Wrong operator"
#     except ValueError:
#         return "Its not a number"
#     except ZeroDivisionError:
#         return "You can't divide by zero"
#     return result
#
# while True:
#     text = input("Operation (to quit press q): ")
#     if text == "q":
#         break
#     print(calculate(text))



# Example 4

# def process(data,index):
#     try:
#         value = data[index]
#         result = 100 / value
#     except IndexError:
#         print("Index out of range")
#     except ZeroDivisionError:
#         print("You can't divide by zero")
#     else:
#         print("Result",result)
#     finally:
#         print("Closing")
#
# nums = [4,0,5]
# process(nums, 0)
# process(nums, 1)
# process(nums, 7)



# Example 5

prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}

def TotalCost(prices,cart):
    total = 0
    for item in cart:
        try:
            quantity = int(cart[item])
            total += quantity * prices[item]
        except ValueError:
            print("Its invalid for item",item)
        except KeyError:
            print("There is no any,",item)
    return total

print("Total cost is",TotalCost(prices,cart))
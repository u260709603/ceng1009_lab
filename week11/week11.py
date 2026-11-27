# Example 1 My and teachers answer
#
# def divisible(n):
#     for i in range(1,n+1):
#         if i % 15 == 0:
#             print("FizzBuzz")
#         elif i % 5 == 0:
#             print("Buzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         else:
#             print(i)
#
# divisible(15)



# Example 2

# def digit_sum(n):
#     total = 0
#     while n > 0:
#         print(n)
#         total = total + n % 10
#         n = n // 10
#     return total
#
# print(digit_sum(5678))



# Example 3

# def alternate_Case(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         else:
#             result = result + s[i].lower()
#     return result
#
# print(alternate_Case("Hello World"))

#
# Example 4 - My answer

# import turtle
# tess = turtle.Turtle()
# wn = turtle.Screen()
# tess.pensize(3)
# wn.bgcolor("lightgreen")
#
# def draw_Poligon(t, sides, length):
#     if sides == 3:
#         t.color("red")
#         t.penup()
#         t.goto(-150, -30)
#         t.pendown()
#     elif sides == 4:
#         t.color("yellow")
#         t.penup()
#         t.goto(-30, -30)
#         t.pendown()
#     elif sides == 5:
#         t.color("blue")
#         t.penup()
#         t.goto(90,-30)
#         t.pendown()
#     for i in range(sides):
#         t.forward(length)
#         t.left(360/sides)
#
# draw_Poligon(tess, 3, 50)
# draw_Poligon(tess, 4, 50)
# draw_Poligon(tess, 5, 50)
#
# wn.exitonclick()



# Example 4  - teachers answer

# import turtle
#
# def draw_polygon(t ,sides, length):
#     for i in range(sides):
#         t.forward(length)
#         t.left(360/sides)
#
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.pensize(3)
# colors = ("red","yellow","blue")
#
# for i in range(3):
#     t.penup()
#     t.goto(-150 + i * 120 ,-30)
#     t.pendown()
#     t.color(colors[i])
#     draw_polygon(t, i + 3, 50)
#
# wn.exitonclick()



# # Example 5 my solution
#
# import turtle
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# tess = turtle.Turtle()
#
# def  filled_square(t,sides,length):
#     t.penup()
#     t.goto(-165,-25)
#     t.pendown()
#     for i in range(5):
#             if i % 2 == 0:
#                 t.begin_fill()
#                 for i in range(sides):
#                     t.forward(length)
#                     t.left(90)
#                 t.fillcolor("red")
#                 t.end_fill()
#                 t.penup()
#                 t.forward(70)
#                 t.pendown()
#             else:
#                 t.begin_fill()
#                 for i in range(sides):
#                     t.forward(length)
#                     t.left(90)
#                 t.fillcolor("blue")
#                 t.end_fill()
#                 t.penup()
#                 t.forward(70)
#                 t.pendown()
#
# filled_square(tess,4,50)
# wn.exitonclick()



# Example 5 - teachers solution

# import turtle
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
#
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i * 70, -25)
#     t.pendown()
#     if i % 2 == 0:
#         filled_square(t, 50, "red")
#     else:
#         filled_square(t, 50, "blue")
#
# wn.exitonclick()



# Example 6

# import turtle
#
# def draw_squares(t, size):
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# wn = turtle.Screen()
# wn.bgcolor("lightgreen")
# t = turtle.Turtle()
# t.pensize(2)
#
# for i in range(12):
#     draw_squares(t, 100)
#     t.left(30)
#
# w.exitonclick()



# Example 7

# import turtle
# wn = turtle.Screen()
# t = turtle.Turtle()
# wn.bgcolor("lightgreen")
#
# def drawsquares(t, size, filled):
#     if filled:
#         t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     if filled:
#         t.end_fill()
#
# size = 40
#
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120 + col * size, -120 + row * size)
#         t.pendown()
#         drawsquares(t, size, (row + col) % 2 == 0)
#
# wn.exitonclick()


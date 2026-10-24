# Name: Shaina Aguon
# Assignment: P4LAB1
# Course: CTI-110
# Description: This program uses python turtle graphics
# along with a for loop and while loop to draw a house.

import turtle

# Setup screen and turtle
screen = turtle.Screen()
screen.bgcolor("lightblue")

t = turtle.Turtle()
t.shape("turtle")
t.color("darkgreen")
t.pensize(3)
t.speed(3)

side_length = 150

# Position safely without goto
t.penup()
t.backward(75)
t.right(90)
t.forward(75)
t.left(90)
t.pendown()

# 1. Draw the Square (House Base) using a FOR loop
for _ in range(4):
    t.forward(side_length)
    t.left(90)

# 2. Walk up to the top-left corner
t.left(90)
t.forward(side_length)
t.setheading(0)
t.pendown()

# 3. Draw the Triangle (Roof) using a WHILE loop
counter = 0
while counter < 3:
    t.forward(side_length)
    t.left(120)
    counter += 1

# Finish up
t.hideturtle()
screen.mainloop()
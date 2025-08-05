import turtle
from turtle import Turtle, Screen
import random


colors = [(199, 175, 117), (124, 36, 24), (210, 221, 213), (168, 106, 57), (186, 158, 53), (6, 57, 83), (109, 67, 85), (113, 161, 175), (22, 122, 174), (64, 153, 138), (39, 36, 36), (76, 40, 48), (9, 67, 47), (90, 141, 53), (181, 96, 79), (132, 40, 42), (210, 200, 151), (141, 171, 155), (179, 201, 186), (172, 153, 159), (212, 183, 177), (176, 198, 203)]
turtle.colormode(255)
timmy = Turtle()
screen = Screen()
screen.bgcolor("white smoke")
screen.setup(width=400, height=400)


def start():
    timmy.penup()
    timmy.hideturtle()
    timmy.color("white")
    timmy.goto(-150,-166)
    timmy.speed(0)


def row():
    for k in range(10):
        timmy.pendown()
        timmy.dot(11, random.choice(colors))
        timmy.penup()
        timmy.forward(33)


def next_row():
    timmy.backward(330)
    timmy.left(90)
    timmy.forward(33)
    timmy.right(90)
    return

def painting():

    start()
    for x in range(11):
        row()
        next_row()

painting()




all_turtles = []
for turtle_index in range(10):
    new_turtle = Turtle("turtle")
    new_turtle.color(random.choice(colors))
    new_turtle.penup()
    new_turtle.goto(-150, (-150 +(33 * turtle_index)))
    all_turtles.append(new_turtle)



player = all_turtles[0]
player.forward(30)

def move_player():
    player.forward(5)


user_answer = screen.textinput(title="Hello welcome to the turtle race", prompt="Which turtle is going to win? ")
if user_answer:
    game_on = True
while game_on:
    for one_turtle in all_turtles:
        one_turtle.forward(random.randint(0,33))
        if one_turtle.xcor() > 150:
            print("GGs")
            game_on = False










screen.exitonclick()


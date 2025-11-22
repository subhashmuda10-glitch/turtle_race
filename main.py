from turtle import Turtle,Screen
import random

race_on=False

tur=Turtle()
screen=Screen()
screen.setup(width=600,height=400)
bet=screen.textinput(title="which turtle will win?", prompt="Choose the color:")
colors=["red","orange","yellow","blue","green","purple","black"]
turtles=["a","b","c","d","e","f","g"]
i=0
y=-150
for i in range(len(turtles)):
    turtles[i]=Turtle(shape="turtle")
    turtles[i].color(colors[i])
    turtles[i].penup()
    turtles[i].goto(-285,y)
    y+=50
    i+=1

if bet:
    race_on=True

while race_on:
    for turtle in turtles:
        if turtle.xcor()>280:
            race_on=False
            win=turtle.pencolor()
            if win==bet:
                print(f"YOU WON,{win} color turtle won the race")
            else:
                print(f"YOU LOSE,{win} color turtle won the race")
        distance=random.randint(1,10)
        turtle.forward(distance)

screen.exitonclick()
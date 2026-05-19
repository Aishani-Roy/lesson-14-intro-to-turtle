import turtle
turtle.Screen().bgcolor("black")
turtle.Screen().setup(1000,1000)
pen = turtle.Turtle()
pen.speed(0)
pen.width(2)
pen.hideturtle()
colors = ["red","orange","yellow","green","blue","purple"]
length = 250
angle = 360/7
for i in range(360):
    pen.pencolor(colors[i % 6])
    pen.forward(i)
    pen.right(59)
turtle.done()
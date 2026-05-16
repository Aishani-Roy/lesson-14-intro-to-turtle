import turtle
turtle.Screen().bgcolor("purple")
turtle.Screen().setup(400,600)
pen=turtle.Turtle()
sides=int(input("enter number of sides for polygon:"))
angle=360/sides
length=80
for i in range(sides):
    pen.forward(length)
    pen.right(angle)
turtle.done()    

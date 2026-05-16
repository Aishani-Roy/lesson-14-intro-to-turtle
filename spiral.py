import turtle
turtle.Screen().bgcolor("purple")
turtle.Screen().setup(400,600)
pen=turtle.Turtle()
sides=int(input("enter number of sides for polygon:"))
angle=360/sides
length=8
while True:
    for i in range(sides): 
        pen.forward(length)
        length=length+2
        pen.right(angle)
turtle.done()    

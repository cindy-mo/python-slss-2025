for counter in range(100):
    counter = counter * 50
    # Cookie Making
    # Set the colour of our choco chip cookie
    mike.color("brown")
    # Draw a circle to represent our cookie
    mike.shapesize(1)
    mike.pu()
    mike.setheading(0)   # mike points east
    mike.goto(-5 + counter, -30 + counter)
    mike.pd()
    mike.circle(30)
    # Put a chocolate chip at the top-right
    mike.pu()
    mike.goto(10 + counter, 10 + counter)
    mike.stamp()
    # Put a chocolate chip at the bottom-right
    mike.goto(10 + counter, -10 + counter)
    mike.stamp()
    # Put a choco chip at the bottom-left
    mike.goto(-10 + counter, -10 + counter)
    mike.stamp()
    # Choco chip at the top-left
    mike.goto(-10 + counter, 10 + counter)
    mike.stamp()
    # Chocolate chip in the middle
    mike.goto(0 + counter, 0 + counter)
    mike.stamp()

# Drawing and Loops
# Author: cindy
# 14 October 2025





import turtle
window = turtle.Screen()  # Set up the window and its attributes
window.bgcolor("orange")

boo = turtle.Turtle()
boo.turtlesize(8)  # set size
boo.shape("turtle") # shape
boo.color("yellow")

boo.speed(10)
boo.forward(30)
boo.right(400)
boo.forward(300)
boo.right(500)
boo.forward(300)
boo.right(400)
boo.forward(300)
boo.right(400)


#______.circle(radius: int)
#______.goto(x: int, y:int)
window.exitonclick()

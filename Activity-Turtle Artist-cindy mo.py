# Turtle Artist
# Author:cindy
# 28 October

import turtle

COLORS = {"gold":"#FFD700",
"rosewood":"#65000B",
"orange":"#FFA000"
}
wn = turtle.Screen()
wn.bgcolor("#CDEAFF")

s = turtle.Turtle()


#lines
s.color("#96765E")
s.pensize(5)

s.speed(0)
s.left(90)
s.forward(240)

# move to the lower left edge of the circle
s.penup()
s.goto(-40, 8)
# draw a straight line up
s.pendown()
s.forward(225)

# move to the top of the circle
s.penup()
s.color("#FFD700")
s.goto(-10, 240)
s.pendown()

for i in range(4):
    s.begin_fill()
    s.circle(120, 270)
    s.setheading(s.heading() - 180)
    s.end_fill()

s.pu()
s.goto(105,115)
s.pd()
#circle
s.color("#65000B")
s.begin_fill()
s.circle(120)
s.end_fill()

s.pu()
s.pensize(30)
s.pencolor("green")
s.goto(-10, -15)
s.pd()
s.backward(400)

wn.exitonclick()
#s.fillcolor("#FFD700")

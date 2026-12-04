import turtle

t = turtle.Turtle()
t.speed(5)
t.pensize(3)

# Draw petals
for i in range(6):
    t.circle(80, 60)
    t.left(120)
    t.circle(80, 60)
    t.left(120)
    t.left(60)

# Draw stem
t.penup()
t.goto(0, 0)
t.setheading(270)
t.pendown()
t.color("green")
t.pensize(5)
t.forward(180)

turtle.done()
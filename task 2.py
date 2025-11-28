import turtle


def koch_curve(length, level):
    if level == 0:
        turtle.forward(length)
    else:
        koch_curve(length / 3, level - 1)
        turtle.left(60)
        koch_curve(length / 3, level - 1)
        turtle.right(120)
        koch_curve(length / 3, level - 1)
        turtle.left(60)
        koch_curve(length / 3, level - 1)


recursion_level = 3  # Змініть рівень рекурсії тут
side_length = 300

turtle.speed(0)
turtle.penup()
turtle.goto(-side_length / 2, 100)
turtle.pendown()

for _ in range(3):
    koch_curve(side_length, recursion_level)
    turtle.right(120)

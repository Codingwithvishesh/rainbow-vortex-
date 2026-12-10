import colorsys
import turtle
import recorder

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colorful Rotating Animation")

# Turtle setup
t = turtle.Turtle()
t.speed(0)  # maximum speed for smooth drawing
t.hideturtle()
t.pensize(3)

turtle.tracer(3)  # skip frames to keep the animation fast and smooth
recorder.start("rainbow_vortex", every=1, zoom=0.85, center=(-1, -2))

h = 0.1  # starting hue

for i in range(350):
    # Rainbow color from the HSV color space
    c = colorsys.hsv_to_rgb(h, 1, 1)
    t.pencolor(c)

    # Rotating geometric pattern
    t.forward(i * 1.5)
    t.left(119)  # the angle that makes the pattern hypnotic
    t.forward(i / 2)
    t.right(60)

    h += 0.008  # color change speed

recorder.stop()
# Keep the window open
turtle.done()

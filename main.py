import turtle

# Create a turtle object
pen = turtle.Turtle()

# Draw a square
for i in range(4):
    pen.forward(100)   # move forward 100 units
    pen.right(90)      # turn right 90 degrees

# Keep the window open
turtle.done()

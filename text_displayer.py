from turtle import Turtle
FONT = ("courier", 8, "normal")

class TextDisplayer(Turtle):

    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()

    def write_state_name(self, name, x, y):
        self.goto(x, y)
        self.write(arg=name, align="center", font=FONT)
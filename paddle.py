from turtle import Turtle, Screen

class Paddle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)

        self.speed_move = 30
        self.moving_up = False
        self.moving_down = False

        self.move_loop()

    def move_loop(self):
        if self.moving_up and self.ycor() < 250:
            self.sety(self.ycor() + self.speed_move)
        if self.moving_down and self.ycor() > -250:
            self.sety(self.ycor() - self.speed_move)

        self.getscreen().ontimer(self.move_loop, 20)

    def go_up_start(self):
        self.moving_up = True

    def go_down_start(self):
        self.moving_down = True

    def go_up_stop(self):
        self.moving_up = False

    def go_down_stop(self):
        self.moving_down = False

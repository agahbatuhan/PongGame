from turtle import Screen
from paddle import Paddle
from ball import Ball
from score import ScoreBoard
import time

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
score = ScoreBoard()

screen.listen()

# Sağ paddle tuşları
screen.onkeypress(r_paddle.go_up_start, "Up")
screen.onkeyrelease(r_paddle.go_up_stop, "Up")
screen.onkeypress(r_paddle.go_down_start, "Down")
screen.onkeyrelease(r_paddle.go_down_stop, "Down")

# Sol paddle tuşları
screen.onkeypress(l_paddle.go_up_start, "w")
screen.onkeyrelease(l_paddle.go_up_stop, "w")
screen.onkeypress(l_paddle.go_down_start, "s")
screen.onkeyrelease(l_paddle.go_down_stop, "s")

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # Duvar çarpması
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # Paddle çarpışmaları
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 and ball.x_move > 0:
        ball.setx(320)
        ball.bounce_x()

    if ball.distance(l_paddle) < 50 and ball.xcor() < -320 and ball.x_move < 0:
        ball.setx(-320)
        ball.bounce_x()

    # Skor ve reset
    if ball.xcor() > 380:
        ball.reset_position()
        score.l_point()
    if ball.xcor() < -380:
        ball.reset_position()
        score.r_point()

screen.exitonclick()
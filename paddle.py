# Paddle for Breakaway
from turtle import Turtle


class Paddle(Turtle):
    """Creates the paddle for the game and governs its movement"""
    def __init__(self):
        super().__init__()
        self.color("#CC5500")
        self.shape("square")
        self.penup()
        self.setheading(180)
        self.resizemode("user")
        self.shapesize(stretch_len=4, stretch_wid=1)
        self.speed("fastest")
        self.goto(0, -350)
        self.moving_left = False
        self.moving_right = False
        
    def move_left(self):
        "move paddle left"
        # remember to adjust these when the paddle size changes.
        if self.xcor()>-300:
            self.forward(10)
    
    
    def move_right(self):
        "move paddle right"
        # remember to adjust these when the paddle size changes. 
        if self.xcor() < 300:
            self.backward(10)
            
            
    def shrink_paddle(self):
        self.shapesize(stretch_len=2, stretch_wid=1)

    
    def reset_paddle(self):
        self.shapesize(stretch_len=4, stretch_wid=1)
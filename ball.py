# Create the ball and govern ball movement

from turtle import Turtle
import random
import math


class Ball(Turtle):
    """20 * 20 ball for Breakaway the Game"""
    def __init__(self):
        super().__init__()
        self.shape('circle')
        self.color('#F28C28')
        self.penup()
        self.speed(0) # fastest
        self.goto(0,0)
        self.speed_list = [4,6,8,10]
        self.stage = 0
        self.move_speed = 0.01 # "this is fast. 0.01 is very fast. Lower=faster"
        self.dx = 0
        self.dy = 0
        self.just_bounced = False
        
        
    def move(self):
        """Moves the ball"""
        self.goto(self.xcor() + self.dx,
                  self.ycor() + self.dy)
        
    def bounce_y(self):
        """Simulates the ball's bounce of wall, sides, and paddle"""
        self.dy *= -1
        
    def bounce_x(self):
        self.dx *= -1

               
    def reset(self):
        """Sets the ball in the middle and sends it in opposite direction"""
        self.goto(0,-320)
        self.move_speed = 0.01
        
        # Random raw direction components
        raw_dx = random.uniform(-2, 2)
        raw_dy = random.uniform(0.5, 2)
        
        # normalize to match the speed tier
        magnitude = math.sqrt(raw_dx**2 + raw_dy**2)
        base_speed = self.speed_list[self.stage]
        
        self.dx = (raw_dx / magnitude) * base_speed
        self.dy = (raw_dy / magnitude) * base_speed

        
    def increase_speed(self):
        # Increases ball speed
        if self.stage < len(self.speed_list) - 1:
            self.stage += 1

            # Scale dx/dy to new magnitude
            magnitude = math.sqrt(self.dx**2 + self.dy**2)
            new_speed = self.speed_list[self.stage]

            scale = new_speed / magnitude
            self.dx *= scale
            self.dy *= scale
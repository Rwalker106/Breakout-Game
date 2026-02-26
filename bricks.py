# Creates the brick and their behavior.

from turtle import Turtle

class Brick(Turtle):
    """_summary_

    Args:
        Turtle (_type_): _description_
    """
    def __init__(self, color):
        super().__init__()
        self.shape("brick")
        self.setheading(90)
        self.color("black", color)
        self.shapesize(1,1,5)
        self.penup()
        self.speed(0) # Same as 'fastest'
        
        

class Wall:
    def __init__(self):
        self.bricks = []
        self.first_orange_block = False
        self.first_red_block = False
        self.hit_above_red_row = False
        self.wall_cleared = 0
        
    def make_wall(self):
        colors = ['yellow', 'yellow', 'green', 'green', 'orange', 'orange', 'red', 'red']
        brick_width = 40
        brick_height = 20
        start_y = 50

        for row_index, color in enumerate(colors):
            y = start_y + row_index * brick_height
            for x in range(-280, 281, brick_width):  # adjusted range to center the wall
                brick = Brick(color)
                brick.goto(x, y)
                self.bricks.append(brick)
        return self.bricks
                

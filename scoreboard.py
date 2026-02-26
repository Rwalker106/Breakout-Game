# Scoreboard for breakaway game. 

# Points: yellow 1, green 3, orange 5 and red 7

from turtle import Turtle

POINT_VALUES = { "yellow": 1, 
                        "green": 3, 
                        "#FFAC1C": 5, 
                        "red": 7 }

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        
        # Values
        self.points = 0
        self.stage = 1
        self.lives = 3
        self.hideturtle()
        self.penup()
               
        
        # Score Writer
        self.score_writer = Turtle()
        self.score_writer.color('white')
        self.score_writer.penup()
        self.score_writer.hideturtle()
        self.score_writer.goto(200, 300)
        
        # STAGE / Level
        self.stage_writer = Turtle() 
        self.stage_writer.hideturtle() 
        self.stage_writer.penup() 
        self.stage_writer.color("white") 
        self.stage_writer.goto(-200, 300)
        
        # Lives
        self.lives_writer = Turtle() 
        self.lives_writer.hideturtle() 
        self.lives_writer.penup() 
        self.lives_writer.color("orange") 
        self.lives_writer.goto(0, 300)
        
        self.game_over_writer = Turtle()
        self.game_over_writer.hideturtle()
        self.game_over_writer.penup()
        self.game_over_writer.color('red')
                
        self.update_all()
    #________________________________________#
    # UPDATE METHODS
    #________________________________________#
    def update_all(self):
        self.update_scoreboard()
        self.update_speed_stage()
        self.update_lives_left()
    
    def update_scoreboard(self):
        self.score_writer.clear()
        self.score_writer.write(f"Score: {self.points}", align="center", font=('Courier', 20, 'normal'))
        
    
    def update_speed_stage(self):
        self.stage_writer.clear()
        self.stage_writer.write(f"Speed: {self.stage}", align="center", font=('Courier', 20, 'normal'))
        
    def update_lives_left(self):
        self.lives_writer.clear()
        self.lives_writer.write(f"Lives: {self.lives}", align="center", font=('Courier', 20, 'normal') )
        
    def add_points(self, brick_color,):
        self.points += POINT_VALUES.get(brick_color, 0)
        self.update_scoreboard()
    
        
    def stage_plus(self):
        self.stage += 1
        self.update_speed_stage()
        
    
    def lives_lost(self):
        self.lives -= 1
        self.update_lives_left()
        
        
    def game_over(self):
        self.game_over_writer.goto(0, 50)
        self.game_over_writer.write("GAME OVER", align="center", font=('Courier', 40, 'bold'))
        self.game_over_writer.goto(0, -20)
        self.game_over_writer.write("Press Space to play again", align="center", font=('Courier', 20, 'normal'))
        self.game_over_writer.goto(0, -60)
        self.game_over_writer.write("or Esc to quit", align="center", font=('Courier', 20, 'normal'))
        
    def user_won(self):
        self.game_over_writer.goto(0, 0)
        self.game_over_writer.write("YOU WON!!!!", align="center", font=('Courier', 30, 'bold'))
        self.game_over_writer.goto(0,-30)
        self.game_over_writer.write("Press Space Bar", align="center", font=('Courier',30, 'bold' ))
        self.game_over_writer.goto(0, -50)
        self.game_over_writer.write("to play again", align="center", font=('Courier', 30, 'bold'))
        self.game_over_writer.goto(0, -80)
        self.game_over_writer.write("or Esc to close.", align="center", font=('Courier', 30, 'bold'))
        
    def cleared_first_wall(self):
        self.game_over_writer.goto(0, -100)
        self.game_over_writer.write("First wall cleared!", align="center", font=('Courier', 30, 'bold'))
        self.game_over_writer.goto(0, -130)
        self.game_over_writer.write("Let's try for Wall 2", align="center", font=('Courier', 30, 'bold'))
        
    def game_reset(self):
        self.points = 0
        self.stage = 1
        self.lives = 3
        self.game_over_writer.clear()
    

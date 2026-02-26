# Breakaway - atari

from turtle import Screen
from paddle import Paddle
from bricks import Wall
from ball import Ball
from time import sleep
from scoreboard import ScoreBoard
import turtle


class Game:
    def __init__(self):
        self.screen = Screen()
        self.hits = 0
        self.paddle_half_size = 40
        self.game_is_on = True
        self.setup_screen()
        self.wall = Wall()
        self.wall.make_wall()  # creates the wall
        self.sb = ScoreBoard() # creates the scoreboard
        self.setup_controls()
        # Create the overlay turtle
        self.overlay = turtle.Turtle()
        self.blink_overlay = turtle.Turtle()
        self.game_over_shown = False
        

    def setup_screen(self):
        """Screen Settings """

        self.screen.bgcolor('black')
        self.screen.setup(width=640, height=800)
        self.screen.setworldcoordinates(-320, -400, 320, 400)
        self.screen.title("Breakaway")
        self.screen.tracer(0) 
        # 40px wide, 20px tall brick (adjust as needed) 
        turtle.register_shape( "brick", ( (-20, -10), (20, -10), (20, 10), (-20, 10) ) )
        self.ball = Ball()
        self.paddle = Paddle()
        self.ball.reset()
        
       
    def setup_controls(self):
        # User controls
        self.screen.listen()
        self.screen.onkeypress(self.start_move_left, "Left")
        self.screen.onkeypress(self.start_move_left, "a")
        self.screen.onkeypress(self.start_move_right, "Right")
        self.screen.onkeypress(self.start_move_right, "d")
        self.screen.onkeypress(self.screen.bye, 'Escape')

        # Release
        self.screen.onkeyrelease(self.stop_move_left, "Left")
        self.screen.onkeyrelease(self.stop_move_left, "a") 
        self.screen.onkeyrelease(self.stop_move_right, "Right") 
        self.screen.onkeyrelease(self.stop_move_right, "d")

    def play_game(self):
        
        self.ball.move()
        # Detecting upper and lower limits
        if self.ball.ycor() > 380:
            # Broken through upper red row
            self.paddle.shrink_paddle()
            self.paddle_half_size = 20
            self.ball.bounce_y()
            
        # Keeping ball within the sides of the game
        if self.ball.xcor() > 315 or self.ball.xcor() < -315:
            self.ball.bounce_x()
        
            
        # Checking for the ball intercepting the paddle
        paddle_left = self.paddle.xcor() - self.paddle_half_size 
        paddle_right = self.paddle.xcor() + self.paddle_half_size 
        paddle_top = self.paddle.ycor() + 10 
        paddle_bottom = self.paddle.ycor() - 10 
        ball_left = self.ball.xcor() - 10 
        ball_right = self.ball.xcor() + 10 
        ball_top = self.ball.ycor() + 10 
        ball_bottom = self.ball.ycor() - 10
        
        if (ball_bottom <= paddle_top and
            ball_top > paddle_top and
            ball_right >= paddle_left and
            ball_left <= paddle_right and 
            ball_bottom > paddle_bottom):
        
            self.ball.bounce_y()

            self.hits += 1
            if self.hits == 4:
                self.ball.increase_speed()
                self.sb.stage_plus()
            elif self.hits == 12:
                self.ball.increase_speed()
                self.sb.stage_plus()
        if self.ball.ycor() < -390: # lost
            self.sb.lives_lost( )
            self.ball.reset()
            
        # Checking for the ball intercepting the bricks in the wall
        if self.ball.just_bounced:
            self.ball.just_bounced = False
        else:
            for brick in self.wall.bricks[:]:  # safe copy
                # bounding box collision
                if (abs(self.ball.xcor() - brick.xcor()) < 30 and
                        abs(self.ball.ycor() - brick.ycor()) < 20):
                    brick.hideturtle()
                    self.wall.bricks.remove(brick)
                    
                    # Update Screen before moving the ball
                    self.screen.update()
                    # Now we can bounce the self.ball
                    self.ball.bounce_y()
                    self.ball.just_bounced = True # skip next frame's brick check
                    # now push ball out of the brick
                    self.ball.sety(self.ball.ycor() - 25)
                    
                    # Score and speed logic
                    self.sb.add_points(brick.fillcolor())
                    if brick.fillcolor()=="orange" and not self.wall.first_orange_block:
                        self.ball.increase_speed()
                        self.wall.first_orange_block = True
                        self.sb.stage_plus()
                    if brick.fillcolor() == 'red' and not self.wall.first_red_block:
                        self.ball.increase_speed()
                        self.wall.first_red_block = True
                        self.sb.stage_plus()
                    if len(self.wall.bricks) == 0:
                        self.wall_cleared()
                        break
    
    def wall_cleared(self):
        """User clears all the bricks"""
        self.wall.wall_cleared += 1
        if self.wall.wall_cleared >= 2:
            self.sb.user_won()
            self.game_is_on = False 
        else:
            self.sb.cleared_first_wall()
            sleep(2)
            self.reset_game()

        
        
    def start_move_left(self):
        self.paddle.moving_left = True

    def stop_move_left(self):
        self.paddle.moving_left = False

    def start_move_right(self):
        self.paddle.moving_right = True

    def stop_move_right(self):
        self.paddle.moving_right = False
        
    def reset_game(self):
        self.sb.game_reset()
        self.ball.reset()
        self.hits = 0
        self.paddle_half_size = 40
        self.wall.wall_cleared = 0
        self.wall.make_wall() # rebuild the bricks
        self.game_is_on = True
        self.game_over_shown = False
        self.run()
        
    def wait_for_input(self):
        """Pauses the game and waits for space or esc"""
        self.waiting = True
        
        def resume():
            self.screen.onkeypress(None, "space") # unbind immediatley after use
            self.waiting = False
            self.reset_game()
            
        self.screen.onkeypress(self.reset_game, "space")
        self.screen.onkeypress(self.screen.bye, 'Escape')
        
        while self.waiting:
            sleep(0.05) # tiny sleep window
            self.screen.update()

        
    def run(self):
        self.screen.onkeypress(None, "space")
        self.remove_overlay()
        # Game Loop
        while self.game_is_on:
            if self.sb.lives == 0 and not self.game_over_shown:
                self.sb.game_over()
                self.game_over_shown = True
                self.screen.update()
                self.wait_for_input()
            else:        
                self.play_game()
                # Paddle movements
                if self.paddle.moving_left:
                    self.paddle.move_left()
                if self.paddle.moving_right:
                    self.paddle.move_right() 

                sleep(self.ball.move_speed)
                self.screen.update()        


    def draw_overlay(self):
        # Setup the screen
        # screen = turtle.Screen()
        # screen.bgcolor("black")
        # screen.setup(width=640, height=800)
        # screen.tracer(0) # Stops animation for instant drawing

        
        self.overlay.hideturtle()
        self.overlay.penup()
        self.overlay.color("white")

        # 1. Draw Title
        self.overlay.goto(0, 350)
        self.overlay.write("BREAKAWAY", align="center", font=("Courier", 40, "bold"))

        # 2. Draw Objective Box
        self.overlay.goto(0, 250)
        self.overlay.write("OBJECTIVE:", align="center", font=("Courier", 18, "bold"))
        self.overlay.goto(0, 230)
        self.overlay.write("Clear all the bricks twice to win!", align="center", font=("Courier", 14, "normal"))

        # 3. Draw Controls
        self.overlay.goto(0, -20)
        self.overlay.write("CONTROLS:", align="center", font=("Courier", 18, "bold"))
        
        # Table-like layout for controls
        controls = [
            ("Left Arrow or A", "Move Paddle Left"),
            ("Right Arrow or D", "Move Paddle Right"),
            ("Esc", "to exit")
        ]
        
        start_y = -50
        for key, action in controls:
            self.overlay.goto(-200, start_y)
            self.overlay.write(key, align="left", font=("Courier", 12, "bold"))
            self.overlay.goto(200, start_y)
            self.overlay.write(action, align="right", font=("Courier", 12, "italic"))
            start_y -= 25

        def blink():
            if self.blink_state:
                self.blink_overlay.clear()
            else:
                self.blink_overlay.write("HIT SPACEBAR TO START", align="center", font=("Courier", 20))
            self.blink_state = not self.blink_state
            self.screen.ontimer(blink, 1000) # blinks every 500 ms
            

        # 4. Flashy "Start" Message
        self.blink_overlay.hideturtle()
        self.blink_overlay.penup()
        self.blink_overlay.goto(0, -180)
        self.blink_overlay.color("yellow")
        self.blink_overlay.write("HIT SPACEBAR TO START", align="center", font=("Courier", 20))
        self.blink_state = False        
        blink()
        self.screen.onkeypress(self.run, "space")
        self.screen.onkeypress(self.screen.bye, 'Escape')
        self.screen.update()
        
    def remove_overlay(self):
        """Remove the overlay once the game starts."""
        self.overlay.clear()
        self.blink_overlay.clear()

        

if __name__ == "__main__":
    game = Game()
    game.draw_overlay()
    # Keep window open 
    turtle.done()
        


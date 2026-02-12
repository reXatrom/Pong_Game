import arcade
import json
import random
import math

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Pong Game"

# Paddle constants
PADDLE_WIDTH = 15
PADDLE_HEIGHT = 90
PADDLE_SPEED = 5
PADDLE_OFFSET = 50

# Ball constants
BALL_SIZE = 15
BALL_SPEED = 4

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)

# Game constants
WINNING_SCORE = 5
SAVE_FILE = "game_save.json"


class Paddle(arcade.Sprite):
    """Paddle sprite for the game"""
    
    def __init__(self, center_x, center_y, color):
        super().__init__()
        self.color = color
        self.width = PADDLE_WIDTH
        self.height = PADDLE_HEIGHT
        self.center_x = center_x
        self.center_y = center_y
        self.change_y = 0
        
    def draw(self):
        """Draw the paddle"""
        arcade.draw_lbwh_rectangle_filled(self.center_x - self.width//2, self.center_y - self.height//2, 
                                    self.width, self.height, self.color)
    
    def update(self):
        """Update paddle position"""
        self.center_y += self.change_y
        
        # Keep paddle on screen
        if self.center_y < self.height // 2:
            self.center_y = self.height // 2
        elif self.center_y > SCREEN_HEIGHT - self.height // 2:
            self.center_y = SCREEN_HEIGHT - self.height // 2


class Ball(arcade.Sprite):
    """Ball sprite for the game"""
    
    def __init__(self):
        super().__init__()
        self.color = WHITE
        self.width = BALL_SIZE
        self.height = BALL_SIZE
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2
        self.change_x = BALL_SPEED * random.choice([-1, 1])
        self.change_y = BALL_SPEED * random.choice([-1, 1])
        self.speed_multiplier = 1.0
        
    def draw(self):
        """Draw the ball"""
        arcade.draw_circle_filled(self.center_x, self.center_y, 
                                 self.width // 2, self.color)
    
    def update(self):
        """Update ball position"""
        self.center_x += self.change_x * self.speed_multiplier
        self.center_y += self.change_y * self.speed_multiplier
        
        # Bounce off top and bottom walls
        if self.center_y <= self.width // 2:
            self.center_y = self.width // 2
            self.change_y *= -1
        elif self.center_y >= SCREEN_HEIGHT - self.width // 2:
            self.center_y = SCREEN_HEIGHT - self.width // 2
            self.change_y *= -1
    
    def reset(self):
        """Reset ball to center with random direction"""
        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2
        self.change_x = BALL_SPEED * random.choice([-1, 1])
        self.change_y = BALL_SPEED * random.choice([-1, 1])
        self.speed_multiplier = 1.0


class PongGame(arcade.Window):
    """Main game class"""
    
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(BLACK)
        
        # Game objects
        self.player1_paddle = None
        self.player2_paddle = None
        self.ball = None
        
        # Game state
        self.player1_score = 0
        self.player2_score = 0
        self.game_state = "START"  # START, PLAYING, PAUSED, GAME_OVER
        self.winner = None
        
        # Sound effects (we'll create simple beeps)
        self.paddle_hit_sound = None
        self.score_sound = None
        
        self.setup()
    
    def setup(self):
        """Set up the game"""
        # Create paddles
        self.player1_paddle = Paddle(PADDLE_OFFSET, SCREEN_HEIGHT // 2, WHITE)
        self.player2_paddle = Paddle(SCREEN_WIDTH - PADDLE_OFFSET, 
                                    SCREEN_HEIGHT // 2, WHITE)
        
        # Create ball
        self.ball = Ball()
        
        # Reset scores
        self.player1_score = 0
        self.player2_score = 0
        self.game_state = "START"
        self.winner = None
    
    def on_draw(self):
        """Draw everything"""
        self.clear()
        
        # Draw center line
        for y in range(0, SCREEN_HEIGHT, 20):
            arcade.draw_lbwh_rectangle_filled(SCREEN_WIDTH // 2 - 2, y + 2, 4, 16, WHITE)
        
        # Draw scores
        arcade.draw_text(str(self.player1_score), SCREEN_WIDTH // 4, 
                       SCREEN_HEIGHT - 50, WHITE, 48, anchor_x="center")
        arcade.draw_text(str(self.player2_score), 3 * SCREEN_WIDTH // 4, 
                       SCREEN_HEIGHT - 50, WHITE, 48, anchor_x="center")
        
        # Draw game objects
        self.player1_paddle.draw()
        self.player2_paddle.draw()
        self.ball.draw()
        
        # Draw game state messages
        if self.game_state == "START":
            arcade.draw_text("Press SPACE to Start", SCREEN_WIDTH // 2, 
                           SCREEN_HEIGHT // 2, WHITE, 24, anchor_x="center")
        elif self.game_state == "PAUSED":
            arcade.draw_text("PAUSED - Press SPACE to Resume", SCREEN_WIDTH // 2, 
                           SCREEN_HEIGHT // 2, WHITE, 24, anchor_x="center")
        elif self.game_state == "GAME_OVER":
            arcade.draw_text(f"{self.winner} Wins!", SCREEN_WIDTH // 2, 
                           SCREEN_HEIGHT // 2 + 50, GREEN, 36, anchor_x="center")
            arcade.draw_text("Press R to Play Again", SCREEN_WIDTH // 2, 
                           SCREEN_HEIGHT // 2 - 50, WHITE, 24, anchor_x="center")
        
        # Draw controls
        self.draw_controls()
    
    def draw_controls(self):
        """Draw control instructions"""
        controls = [
            "Player 1: W/Z",
            "Player 2: ↑/↓",
            "Space: Start/Pause",
            "R: Reset",
            "S: Save Game",
            "L: Load Game",
            "ESC: Exit"
        ]
        
        y_offset = 120
        for control in controls:
            arcade.draw_text(control, 10, SCREEN_HEIGHT - y_offset, 
                           WHITE, 12, anchor_y="top")
            y_offset += 20
    
    def on_update(self, delta_time):
        """Update game logic"""
        if self.game_state != "PLAYING":
            return
        
        # Update game objects
        self.player1_paddle.update()
        self.player2_paddle.update()
        self.ball.update()
        
        # Check collisions
        self.check_paddle_collision()
        self.check_scoring()
    
    def check_paddle_collision(self):
        """Check if ball hits paddles"""
        # Check left paddle collision
        if (self.ball.center_x - self.ball.width // 2 <= 
            self.player1_paddle.center_x + self.player1_paddle.width // 2 and
            self.ball.center_x - self.ball.width // 2 >= 
            self.player1_paddle.center_x - self.player1_paddle.width // 2 and
            abs(self.ball.center_y - self.player1_paddle.center_y) <= 
            self.player1_paddle.height // 2 + self.ball.width // 2):
            
            if self.ball.change_x < 0:  # Only if ball is moving left
                self.ball.change_x *= -1
                self.ball.speed_multiplier += 0.1  # Speed up slightly
                self.play_paddle_hit_sound()
                
                # Add some spin based on where ball hits paddle
                hit_position = (self.ball.center_y - self.player1_paddle.center_y) / (self.player1_paddle.height // 2)
                self.ball.change_y = BALL_SPEED * hit_position
        
        # Check right paddle collision
        if (self.ball.center_x + self.ball.width // 2 >= 
            self.player2_paddle.center_x - self.player2_paddle.width // 2 and
            self.ball.center_x + self.ball.width // 2 <= 
            self.player2_paddle.center_x + self.player2_paddle.width // 2 and
            abs(self.ball.center_y - self.player2_paddle.center_y) <= 
            self.player2_paddle.height // 2 + self.ball.width // 2):
            
            if self.ball.change_x > 0:  # Only if ball is moving right
                self.ball.change_x *= -1
                self.ball.speed_multiplier += 0.1  # Speed up slightly
                self.play_paddle_hit_sound()
                
                # Add some spin based on where ball hits paddle
                hit_position = (self.ball.center_y - self.player2_paddle.center_y) / (self.player2_paddle.height // 2)
                self.ball.change_y = BALL_SPEED * hit_position
    
    def check_scoring(self):
        """Check if someone scored"""
        # Ball went off left side - Player 2 scores
        if self.ball.center_x < 0:
            self.player2_score += 1
            self.play_score_sound()
            self.ball.reset()
            self.check_winner()
        
        # Ball went off right side - Player 1 scores
        elif self.ball.center_x > SCREEN_WIDTH:
            self.player1_score += 1
            self.play_score_sound()
            self.ball.reset()
            self.check_winner()
    
    def check_winner(self):
        """Check if someone has won"""
        if self.player1_score >= WINNING_SCORE:
            self.game_state = "GAME_OVER"
            self.winner = "Player 1"
        elif self.player2_score >= WINNING_SCORE:
            self.game_state = "GAME_OVER"
            self.winner = "Player 2"
    
    def on_key_press(self, key, modifiers):
        """Handle key press events"""
        if key == arcade.key.ESCAPE:
            self.close()
        
        elif key == arcade.key.SPACE:
            if self.game_state == "START":
                self.game_state = "PLAYING"
            elif self.game_state == "PLAYING":
                self.game_state = "PAUSED"
            elif self.game_state == "PAUSED":
                self.game_state = "PLAYING"
        
        elif key == arcade.key.R:
            self.setup()
        
        # Player 1 controls
        elif key == arcade.key.W:
            self.player1_paddle.change_y = PADDLE_SPEED
        elif key == arcade.key.Z:
            self.player1_paddle.change_y = -PADDLE_SPEED
        
        # Player 2 controls
        elif key == arcade.key.UP:
            self.player2_paddle.change_y = PADDLE_SPEED
        elif key == arcade.key.DOWN:
            self.player2_paddle.change_y = -PADDLE_SPEED
        
        elif key == arcade.key.S:
            self.save_game()
        
        elif key == arcade.key.L:
            self.load_game()
    
    def on_key_release(self, key, modifiers):
        """Handle key release events"""
        # Player 1 controls
        if key == arcade.key.W or key == arcade.key.Z:
            self.player1_paddle.change_y = 0
        
        # Player 2 controls
        elif key == arcade.key.UP or key == arcade.key.DOWN:
            self.player2_paddle.change_y = 0
    
    def save_game(self):
        """Save game state to file"""
        game_state = {
            "player1_score": self.player1_score,
            "player2_score": self.player2_score,
            "ball_x": self.ball.center_x,
            "ball_y": self.ball.center_y,
            "ball_change_x": self.ball.change_x,
            "ball_change_y": self.ball.change_y,
            "ball_speed_multiplier": self.ball.speed_multiplier,
            "paddle1_y": self.player1_paddle.center_y,
            "paddle2_y": self.player2_paddle.center_y,
            "game_state": self.game_state
        }
        
        try:
            with open(SAVE_FILE, 'w') as f:
                json.dump(game_state, f)
            print("Game saved successfully!")
        except Exception as e:
            print(f"Error saving game: {e}")
    
    def load_game(self):
        """Load game state from file"""
        try:
            with open(SAVE_FILE, 'r') as f:
                game_state = json.load(f)
            
            self.player1_score = game_state["player1_score"]
            self.player2_score = game_state["player2_score"]
            self.ball.center_x = game_state["ball_x"]
            self.ball.center_y = game_state["ball_y"]
            self.ball.change_x = game_state["ball_change_x"]
            self.ball.change_y = game_state["ball_change_y"]
            self.ball.speed_multiplier = game_state["ball_speed_multiplier"]
            self.player1_paddle.center_y = game_state["paddle1_y"]
            self.player2_paddle.center_y = game_state["paddle2_y"]
            self.game_state = game_state["game_state"]
            
            print("Game loaded successfully!")
        except FileNotFoundError:
            print("No save file found!")
        except Exception as e:
            print(f"Error loading game: {e}")
    
    def play_paddle_hit_sound(self):
        """Play sound when paddle hits ball"""
        # Create a simple beep sound using arcade's sound system
        # For now, we'll just print a message since we don't have actual sound files
        print("Beep!")
    
    def play_score_sound(self):
        """Play sound when someone scores"""
        print("Score!")


def main():
    """Main function to run the game"""
    game = PongGame()
    arcade.run()


if __name__ == "__main__":
    main()

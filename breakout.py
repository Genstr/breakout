import pygame
import sys
import math

# Initialize Pygame
pygame.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 15
PADDLE_SPEED = 8
BALL_SIZE = 15
BALL_SPEED = 3
BRICK_WIDTH = 75
BRICK_HEIGHT = 20
BRICK_ROWS = 8
BRICK_COLS = 10
BRICK_PADDING = 5

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 100, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)

# Brick colors for different rows
BRICK_COLORS = [RED, RED, ORANGE, ORANGE, YELLOW, YELLOW, GREEN, GREEN]

class Paddle:
    def __init__(self):
        self.x = SCREEN_WIDTH // 2 - PADDLE_WIDTH // 2
        self.y = SCREEN_HEIGHT - 50
        self.width = PADDLE_WIDTH
        self.height = PADDLE_HEIGHT
        self.speed = PADDLE_SPEED
        
    def update(self, keys, mouse_x=None):
        # Mouse control - if mouse position is provided, use it
        if mouse_x is not None:
            self.x = mouse_x - self.width // 2
            # Keep paddle within screen boundaries
            if self.x < 0:
                self.x = 0
            elif self.x > SCREEN_WIDTH - self.width:
                self.x = SCREEN_WIDTH - self.width
        else:
            # Keyboard control fallback
            if keys[pygame.K_LEFT] and self.x > 0:
                self.x -= self.speed
            if keys[pygame.K_RIGHT] and self.x < SCREEN_WIDTH - self.width:
                self.x += self.speed
            
    def draw(self, screen):
        pygame.draw.rect(screen, WHITE, (self.x, self.y, self.width, self.height))
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

class Ball:
    def __init__(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT // 2
        self.size = BALL_SIZE
        self.speed_x = BALL_SPEED
        self.speed_y = -BALL_SPEED
        self.radius = BALL_SIZE // 2
        
    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        
        # Bounce off walls
        if self.x <= self.radius or self.x >= SCREEN_WIDTH - self.radius:
            self.speed_x = -self.speed_x
        if self.y <= self.radius:
            self.speed_y = -self.speed_y
            
    def draw(self, screen):
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.radius)
        
    def get_rect(self):
        return pygame.Rect(self.x - self.radius, self.y - self.radius, self.size, self.size)
        
    def reset(self):
        self.x = SCREEN_WIDTH // 2
        self.y = SCREEN_HEIGHT // 2
        self.speed_x = BALL_SPEED if self.speed_x > 0 else -BALL_SPEED
        self.speed_y = -BALL_SPEED

class Brick:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.width = BRICK_WIDTH
        self.height = BRICK_HEIGHT
        self.color = color
        self.destroyed = False
        
    def draw(self, screen):
        if not self.destroyed:
            pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
            pygame.draw.rect(screen, WHITE, (self.x, self.y, self.width, self.height), 2)
            
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

class BreakoutGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Breakout Game")
        self.clock = pygame.time.Clock()
        
        self.paddle = Paddle()
        self.ball = Ball()
        self.bricks = self.create_bricks()
        
        self.score = 0
        self.lives = 3
        self.font = pygame.font.Font(None, 36)
        self.game_over = False
        self.won = False
        
    def create_bricks(self):
        bricks = []
        start_x = (SCREEN_WIDTH - (BRICK_COLS * (BRICK_WIDTH + BRICK_PADDING) - BRICK_PADDING)) // 2
        start_y = 80
        
        for row in range(BRICK_ROWS):
            for col in range(BRICK_COLS):
                x = start_x + col * (BRICK_WIDTH + BRICK_PADDING)
                y = start_y + row * (BRICK_HEIGHT + BRICK_PADDING)
                color = BRICK_COLORS[row % len(BRICK_COLORS)]
                bricks.append(Brick(x, y, color))
                
        return bricks
        
    def handle_collisions(self):
        ball_rect = self.ball.get_rect()
        
        # Ball-paddle collision
        paddle_rect = self.paddle.get_rect()
        if ball_rect.colliderect(paddle_rect) and self.ball.speed_y > 0:
            # Calculate hit position relative to paddle center
            hit_pos = (self.ball.x - self.paddle.x - PADDLE_WIDTH // 2) / (PADDLE_WIDTH // 2)
            # Adjust ball angle based on hit position
            self.ball.speed_x = BALL_SPEED * hit_pos * 0.75
            self.ball.speed_y = -abs(self.ball.speed_y)
            
        # Ball-brick collisions
        for brick in self.bricks:
            if not brick.destroyed and ball_rect.colliderect(brick.get_rect()):
                brick.destroyed = True
                self.ball.speed_y = -self.ball.speed_y
                self.score += 10
                break
                
    def check_game_state(self):
        # Check if ball fell below paddle
        if self.ball.y > SCREEN_HEIGHT:
            self.lives -= 1
            if self.lives > 0:
                self.ball.reset()
            else:
                self.game_over = True
                
        # Check if all bricks destroyed
        if all(brick.destroyed for brick in self.bricks):
            self.won = True
            
    def draw_ui(self):
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        lives_text = self.font.render(f"Lives: {self.lives}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(lives_text, (10, 50))
        
        if self.game_over:
            game_over_text = self.font.render("GAME OVER - Press R to Restart", True, WHITE)
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
            self.screen.blit(game_over_text, text_rect)
            
        if self.won:
            win_text = self.font.render("YOU WIN! - Press R to Restart", True, WHITE)
            text_rect = win_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
            self.screen.blit(win_text, text_rect)
            
    def reset_game(self):
        self.paddle = Paddle()
        self.ball = Ball()
        self.bricks = self.create_bricks()
        self.score = 0
        self.lives = 3
        self.game_over = False
        self.won = False
        
    def run(self):
        running = True
        mouse_x = None
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r and (self.game_over or self.won):
                        self.reset_game()
                elif event.type == pygame.MOUSEMOTION:
                    mouse_x = event.pos[0]  # Get mouse x position
                        
            if not self.game_over and not self.won:
                keys = pygame.key.get_pressed()
                self.paddle.update(keys, mouse_x)
                self.ball.update()
                self.handle_collisions()
                self.check_game_state()
                
            # Draw everything
            self.screen.fill(BLACK)
            
            if not self.game_over and not self.won:
                self.paddle.draw(self.screen)
                self.ball.draw(self.screen)
                
            for brick in self.bricks:
                brick.draw(self.screen)
                
            self.draw_ui()
            
            pygame.display.flip()
            self.clock.tick(60)
            
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = BreakoutGame()
    game.run()
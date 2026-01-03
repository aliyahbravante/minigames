import pygame
import sys
from enum import Enum

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60
LOOP_DURATION = 60  # seconds

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
PINK = (255, 182, 193)
BLUE = (173, 216, 230)
YELLOW = (255, 255, 153)
GREEN = (144, 238, 144)
RED = (255, 99, 71)
PURPLE = (221, 160, 221)

class GameState(Enum):
    PLAYING = 1
    LOOP_RESET = 2
    WON = 3

class TimeLoopGame:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Time-Loop Escape 🕐")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        self.reset_game()
        
    def reset_game(self):
        self.player_x = 100
        self.player_y = 300
        self.player_speed = 5
        
        self.loop_timer = LOOP_DURATION
        self.loop_count = 0
        self.state = GameState.PLAYING
        
        # Game objects
        self.key_collected = False
        self.switch_activated = False
        self.book_read = False
        self.candle_lit = False
        
        # Positions
        self.key_pos = (400, 200)
        self.switch_pos = (650, 150)
        self.door_pos = (700, 250)
        self.book_pos = (200, 450)
        self.candle_pos = (550, 450)
        
    def draw_character(self, x, y):
        """Draw a cute character"""
        # Body (circle)
        pygame.draw.circle(self.screen, PINK, (int(x), int(y)), 25)
        
        # Eyes
        pygame.draw.circle(self.screen, BLACK, (int(x - 8), int(y - 5)), 4)
        pygame.draw.circle(self.screen, BLACK, (int(x + 8), int(y - 5)), 4)
        
        # Smile
        pygame.draw.arc(self.screen, BLACK, 
                       (int(x - 10), int(y - 5), 20, 15), 
                       3.14, 0, 2)
        
        # Blush
        pygame.draw.circle(self.screen, RED, (int(x - 18), int(y + 3)), 3)
        pygame.draw.circle(self.screen, RED, (int(x + 18), int(y + 3)), 3)
        
    def draw_object(self, pos, color, text, collected=False):
        """Draw game objects"""
        if not collected:
            pygame.draw.rect(self.screen, color, (*pos, 40, 40), border_radius=5)
            label = self.small_font.render(text, True, BLACK)
            self.screen.blit(label, (pos[0] - 10, pos[1] + 45))
            
    def check_collision(self, pos):
        """Check if player is near an object"""
        distance = ((self.player_x - pos[0] - 20) ** 2 + 
                   (self.player_y - pos[1] - 20) ** 2) ** 0.5
        return distance < 50
    
    def handle_input(self):
        """Handle player input"""
        keys = pygame.key.get_pressed()
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.player_x -= self.player_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.player_x += self.player_speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.player_y -= self.player_speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.player_y += self.player_speed
            
        # Keep player in bounds
        self.player_x = max(30, min(WIDTH - 30, self.player_x))
        self.player_y = max(30, min(HEIGHT - 30, self.player_y))
        
        # Interact with objects
        if keys[pygame.K_SPACE]:
            if not self.key_collected and self.check_collision(self.key_pos):
                self.key_collected = True
                
            if self.key_collected and not self.switch_activated and self.check_collision(self.switch_pos):
                self.switch_activated = True
                
            if not self.book_read and self.check_collision(self.book_pos):
                self.book_read = True
                
            if self.book_read and not self.candle_lit and self.check_collision(self.candle_pos):
                self.candle_lit = True
                
            # Check win condition
            if (self.key_collected and self.switch_activated and 
                self.book_read and self.candle_lit and 
                self.check_collision(self.door_pos)):
                self.state = GameState.WON
    
    def update(self, dt):
        """Update game state"""
        if self.state == GameState.PLAYING:
            self.loop_timer -= dt
            
            if self.loop_timer <= 0:
                self.loop_count += 1
                self.loop_timer = LOOP_DURATION
                # Reset player position but keep progress
                self.player_x = 100
                self.player_y = 300
                
    def draw(self):
        """Draw everything"""
        self.screen.fill(BLUE)
        
        # Draw room
        pygame.draw.rect(self.screen, WHITE, (50, 50, WIDTH - 100, HEIGHT - 100))
        
        # Draw objects
        self.draw_object(self.key_pos, YELLOW, "🔑 Key", self.key_collected)
        self.draw_object(self.switch_pos, GREEN, "⚡ Switch", False)
        self.draw_object(self.book_pos, PURPLE, "📖 Book", False)
        self.draw_object(self.candle_pos, RED, "🕯️ Candle", False)
        
        # Draw door
        door_color = GREEN if (self.key_collected and self.switch_activated and 
                               self.book_read and self.candle_lit) else RED
        pygame.draw.rect(self.screen, door_color, (*self.door_pos, 50, 80), border_radius=10)
        door_label = self.small_font.render("🚪 Door", True, BLACK)
        self.screen.blit(door_label, (self.door_pos[0] - 5, self.door_pos[1] + 85))
        
        # Draw player
        self.draw_character(self.player_x, self.player_y)
        
        # Draw UI
        timer_text = self.font.render(f"Time: {int(self.loop_timer)}s", True, BLACK)
        self.screen.blit(timer_text, (10, 10))
        
        loop_text = self.small_font.render(f"Loop #{self.loop_count + 1}", True, BLACK)
        self.screen.blit(loop_text, (10, 50))
        
        # Draw status
        status_y = HEIGHT - 120
        if self.key_collected:
            status = self.small_font.render("✓ Key collected", True, GREEN)
            self.screen.blit(status, (10, status_y))
        if self.switch_activated:
            status = self.small_font.render("✓ Switch activated", True, GREEN)
            self.screen.blit(status, (10, status_y + 25))
        if self.book_read:
            status = self.small_font.render("✓ Book read", True, GREEN)
            self.screen.blit(status, (10, status_y + 50))
        if self.candle_lit:
            status = self.small_font.render("✓ Candle lit", True, GREEN)
            self.screen.blit(status, (10, status_y + 75))
            
        # Instructions
        inst = self.small_font.render("WASD/Arrows: Move | SPACE: Interact", True, BLACK)
        self.screen.blit(inst, (WIDTH - 400, HEIGHT - 30))
        
        # Win message
        if self.state == GameState.WON:
            win_bg = pygame.Surface((WIDTH, HEIGHT))
            win_bg.set_alpha(200)
            win_bg.fill(BLACK)
            self.screen.blit(win_bg, (0, 0))
            
            win_text = self.font.render("🎉 YOU ESCAPED! 🎉", True, YELLOW)
            loops_text = self.small_font.render(f"Loops taken: {self.loop_count + 1}", True, WHITE)
            restart_text = self.small_font.render("Press R to restart", True, WHITE)
            
            self.screen.blit(win_text, (WIDTH // 2 - 150, HEIGHT // 2 - 50))
            self.screen.blit(loops_text, (WIDTH // 2 - 100, HEIGHT // 2))
            self.screen.blit(restart_text, (WIDTH // 2 - 100, HEIGHT // 2 + 40))
        
    def run(self):
        """Main game loop"""
        running = True
        
        while running:
            dt = self.clock.tick(FPS) / 1000.0
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r and self.state == GameState.WON:
                        self.reset_game()
                        
            if self.state == GameState.PLAYING:
                self.handle_input()
                self.update(dt)
                
            self.draw()
            pygame.display.flip()
            
        pygame.quit()
        sys.exit()

# Run the game
if __name__ == "__main__":
    game = TimeLoopGame()
    game.run()
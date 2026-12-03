import pygame
import time
import random


# Makes the class for the snake game
class SnakeGame:
    def __init__(self, window_x=800, window_y=500, snake_speed=10, game_duration=60):
        # Initialize Pygame
        pygame.init()

        # Game window settings
        self.window_x = window_x
        self.window_y = window_y
        self.snake_speed = snake_speed
        self.game_duration = game_duration

        # Colors (not all are correct)
        self.black = pygame.Color(0, 0, 0)
        self.white = pygame.Color(0, 255, 0)
        self.red = pygame.Color(255, 0, 0)
        self.green = pygame.Color(255, 255, 255)
        self.blue = pygame.Color(255, 255, 255)

        # Initialize game window
        pygame.display.set_caption('Snake Game')
        self.game_window = pygame.display.set_mode((self.window_x, self.window_y))

        # FPS controller
        self.fps = pygame.time.Clock()

        # Game state variables
        self.reset_game()
# Reset game code
    def reset_game(self):
        # Place the snake in the middle of the game window
        self.snake_position = [self.window_x // 2, self.window_y // 2]
        self.snake_body = [
            [self.snake_position[0], self.snake_position[1]],
            [self.snake_position[0] - 10, self.snake_position[1]],
            [self.snake_position[0] - 20, self.snake_position[1]],
            [self.snake_position[0] - 30, self.snake_position[1]]
        ]

        # Fruit initial position
        self.fruit_position = self.generate_fruit_position()
        self.fruit_spawn = True

        # Initial direction and score
        self.direction = 'RIGHT'
        self.change_to = self.direction
        self.score = 0
        self.snake_speed = 10

        # Timer setup
        self.start_time = pygame.time.get_ticks()
# Generates the fruit position
    def generate_fruit_position(self):
        # Ensure the fruit is within bounds
        return [
            random.randrange(2, (self.window_x - 20) // 10) * 10,  # Leaves space for the left and right borders
            random.randrange(6, (self.window_y - 20) // 10) * 10  # Leaves space for the top white bar and bottom border
        ]
# Game over code
    def game_over(self, time_expired=False):
        # Creating font objects
        dead_font = pygame.font.SysFont('comic sans', 50)
        time_font = pygame.font.SysFont('comic sans', 40)
        small_font = pygame.font.SysFont('comic sans', 30)

        # Create game over surface
        if time_expired:
            self.score += 200
            pygame.mixer.music.load("mixkit-game-level-completed-2059.wav")
            pygame.mixer.music.play()
            time.sleep(0)
            game_over_text = 'Time Up!'
            # Open high score file
            with open("score.txt", "r") as f:
                high_score = int(f.read().strip())

            player_score = self.score
            # Set high score when current score is higher than high score file score
            if player_score > high_score:
                with open("score.txt", "w") as f:
                    f.write(str(player_score))
                game_over_surface = time_font.render(
                    f'{game_over_text} New High Score: {self.score}', True, self.green)
            else:
                game_over_surface = time_font.render(
                    f'{game_over_text} Score: {self.score}', True, self.green)



        else:
            with open("score.txt", "r") as f:
                high_score = int(f.read().strip())

            player_score = self.score
            pygame.mixer.music.load("mixkit-arcade-retro-game-over-213.wav")
            pygame.mixer.music.play()
            time.sleep(0)
            game_over_text = 'Game Over!'
            if player_score > high_score:
                with open("score.txt", "w") as f:
                    f.write(str(player_score))
                game_over_surface = time_font.render(
                    f'{game_over_text} New High Score: {self.score}', True, self.green)
            else:
                game_over_surface = time_font.render(
                    f'{game_over_text} Score: {self.score}', True, self.green)

        # Create rectangular object
        game_over_rect = game_over_surface.get_rect()
        game_over_rect.midtop = (self.window_x / 2, self.window_y / 4)

        # Draw game over text
        self.game_window.fill(self.black)
        self.game_window.blit(game_over_surface, game_over_rect)

        # Create buttons for Restart and Quit
        restart_button = pygame.Rect(self.window_x / 4, self.window_y / 2, 150, 50)
        quit_button = pygame.Rect(3 * self.window_x / 4 - 150, self.window_y / 2, 150, 50)

        # Draw buttons
        pygame.draw.rect(self.game_window, self.green, restart_button)
        pygame.draw.rect(self.game_window, self.red, quit_button)

        restart_text = small_font.render('Restart', True, self.black)
        quit_text = small_font.render('Quit', True, self.black)

        restart_rect = restart_text.get_rect(center=restart_button.center)
        quit_rect = quit_text.get_rect(center=quit_button.center)

        self.game_window.blit(restart_text, restart_rect)
        self.game_window.blit(quit_text, quit_rect)

        pygame.display.flip()

        # Handle button clicks
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if restart_button.collidepoint(event.pos):
                        self.reset_game()  # Reset the game state
                        self.run()  # Restart the game loop
                    elif quit_button.collidepoint(event.pos):
                        pygame.quit()
                        quit()
# Displays score and time on screen
    def show_score_and_time(self):
        # Create font objects
        font = pygame.font.SysFont('comic sans', 20)
        font2 = pygame.font.SysFont('comic sans', 30)

        # Calculate remaining time
        elapsed_time = (pygame.time.get_ticks() - self.start_time) // 1000
        global remaining_time
        remaining_time = max(0, self.game_duration - elapsed_time)
        with open("score.txt", "r") as f:
            high_score = int(f.read().strip())
        # Display score
        score_surface = font.render(f'High Score: {high_score}', True, (0, 0, 0))
        # Display time
        time_surface = font.render(f'Time: {remaining_time}s', True, (0, 0, 0))
        # Display high score
        high_surface = font2.render(f'Score: {self.score}', True, (0, 0, 0))

        # Create rectangular objects
        score_rect = score_surface.get_rect(topleft=(10, 10))
        time_rect = time_surface.get_rect(topright=(self.window_x - 10, 10))
        high_rect = high_surface.get_rect(center=(400, 23))

        # Display text
        self.game_window.blit(score_surface, score_rect)
        self.game_window.blit(time_surface, time_rect)
        self.game_window.blit(high_surface, high_rect)

        return elapsed_time >= self.game_duration
# Moves the snake
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.change_to = 'UP'
                if event.key == pygame.K_DOWN:
                    self.change_to = 'DOWN'
                if event.key == pygame.K_LEFT:
                    self.change_to = 'LEFT'
                if event.key == pygame.K_RIGHT:
                    self.change_to = 'RIGHT'
# Updates snake orientation
    def update_direction(self):
        # Prevent 180-degree turns
        if self.change_to == 'UP' and self.direction != 'DOWN':
            self.direction = 'UP'
        if self.change_to == 'DOWN' and self.direction != 'UP':
            self.direction = 'DOWN'
        if self.change_to == 'LEFT' and self.direction != 'RIGHT':
            self.direction = 'LEFT'
        if self.change_to == 'RIGHT' and self.direction != 'LEFT':
            self.direction = 'RIGHT'
# Moves snake
    def move_snake(self):
        # Move snake based on direction
        if self.direction == 'UP':
            self.snake_position[1] -= 10
        if self.direction == 'DOWN':
            self.snake_position[1] += 10
        if self.direction == 'LEFT':
            self.snake_position[0] -= 10
        if self.direction == 'RIGHT':
            self.snake_position[0] += 10
# Checks for a collision with self or wall
    def check_collision(self):
        # Wall collision, including the white bar
        if (self.snake_position[0] < 20 or self.snake_position[0] > self.window_x - 20 or
                self.snake_position[1] < 60 or self.snake_position[1] > self.window_y - 20):
            return True

        # Self collision
        for block in self.snake_body[1:]:
            if self.snake_position[0] == block[0] and self.snake_position[1] == block[1]:
                return True

        return False
# Updates snake when food is eaten
    def update_snake_body(self):
        # Insert new snake head

        self.snake_body.insert(0, list(self.snake_position))

        # Check fruit collision
        if (self.snake_position[0] == self.fruit_position[0] and
                self.snake_position[1] == self.fruit_position[1]):
            pygame.mixer.Channel(1).play(pygame.mixer.Sound("eatingsfxwav-14588.mp3"))
            time.sleep(0)
            self.score += 100
            self.snake_speed += 1
            self.fruit_spawn = False
        else:
            # Remove tail if no fruit eaten
            self.snake_body.pop()
# Spawns the fruit on screen using position generated earlier
    def spawn_fruit(self):
        if not self.fruit_spawn:
            self.fruit_position = self.generate_fruit_position()
            self.fruit_spawn = True
# Draws game elements
    def draw(self):
        # Fill background
        self.game_window.fill(self.black)

        # Draw the white bar
        pygame.draw.rect(self.game_window, (255, 255, 255), pygame.Rect(0, 0, self.window_x, 50))

        # Draw the red border
        pygame.draw.rect(self.game_window, self.red, pygame.Rect(0, 50, self.window_x, self.window_y - 50), 10)

        # Draw snake
        for pos in self.snake_body:
            pygame.draw.rect(self.game_window, self.green, pygame.Rect(pos[0], pos[1], 10, 10))

        # Draw fruit
        pygame.draw.rect(self.game_window, self.white,
                         pygame.Rect(self.fruit_position[0], self.fruit_position[1], 10, 10))

        # Show score and time, check if time expired
        time_expired = self.show_score_and_time()

        # Update display
        pygame.display.update()

        return time_expired
# Runs the game with music
    def run(self):
        pygame.mixer.pre_init()
        pygame.mixer.init()
        pygame.mixer.music.set_volume(0.4)
        # 5% chance for 2 meme songs to play, 90 % chance for normal background music
        chance = random.randint(1, 100)
        if chance > 10:
            pygame.mixer.music.load("snake-dance-194344.mp3")
        elif chance == 2 or chance == 3 or chance == 4 or chance == 1 or chance == 5:
            pygame.mixer.music.load("gigachad-phonk-full-song.mp3")
        elif chance == 6 or chance == 7 or chance == 8 or chance == 9 or chance == 10:
            pygame.mixer.music.load("skibidi-toilet-song.mp3")
        pygame.mixer.music.play(loops=-1)
        time.sleep(0)

        while True:
            # Handle events
            self.handle_events()

            # Update snake direction
            self.update_direction()

            # Move snake
            self.move_snake()

            # Update snake body and check fruit collision
            self.update_snake_body()

            # Spawn new fruit if needed
            self.spawn_fruit()

            # Draw game state and check time expiration
            time_expired = self.draw()

            # Check for game over conditions
            if self.check_collision():
                self.game_over()

            # Check if time has expired
            if time_expired:
                self.game_over(time_expired=True)

            if remaining_time == 11:
                pygame.mixer.Channel(2).play(pygame.mixer.Sound("ttsmaker-file-2024-11-28-13-3-36.mp3"))
                time.sleep(0)

            # Control game speed
            self.fps.tick(self.snake_speed)


# Run the game
if __name__ == "__main__":
    game = SnakeGame()
    game.run()
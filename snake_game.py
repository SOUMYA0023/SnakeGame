#!/usr/bin/env python3
import curses
import random
import time

class SnakeGame:
    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.height, self.width = stdscr.getmaxyx()
        
        # Check minimum terminal size
        if self.height < 10 or self.width < 20:
            raise ValueError("Terminal too small. Minimum size: 20x10")
        
        # Initialize game state
        self.snake = [(self.height // 2, self.width // 2)]
        self.direction = curses.KEY_RIGHT
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        
        # Set up curses
        curses.curs_set(0)  # Hide cursor
        stdscr.nodelay(1)   # Don't block on input
        stdscr.timeout(100) # Game speed (milliseconds)
        
        # Initialize colors
        curses.start_color()
        curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)  # Snake
        curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)    # Food
        curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK) # Score

    def generate_food(self):
        """Generate food at random position not on snake"""
        max_attempts = 100
        attempts = 0
        while attempts < max_attempts:
            food = (random.randint(2, self.height - 3), 
                   random.randint(2, self.width - 3))
            if food not in self.snake:
                return food
            attempts += 1
        # Fallback if we can't find a spot
        return (self.height // 2 + 1, self.width // 2 + 1)

    def draw_border(self):
        """Draw game border"""
        for i in range(self.height):
            if 0 <= i < self.height:
                try:
                    self.stdscr.addch(i, 0, '|')
                    if self.width > 1:
                        self.stdscr.addch(i, self.width - 1, '|')
                except curses.error:
                    pass  # Skip if out of bounds
        
        for i in range(self.width):
            if 0 <= i < self.width:
                try:
                    self.stdscr.addch(0, i, '-')
                    if self.height > 1:
                        self.stdscr.addch(self.height - 1, i, '-')
                except curses.error:
                    pass  # Skip if out of bounds

    def draw_snake(self):
        """Draw the snake"""
        for i, segment in enumerate(self.snake):
            y, x = segment
            if 0 <= y < self.height and 0 <= x < self.width:
                try:
                    if i == 0:  # Head
                        self.stdscr.addch(y, x, 'O', curses.color_pair(1) | curses.A_BOLD)
                    else:  # Body
                        self.stdscr.addch(y, x, 'o', curses.color_pair(1))
                except curses.error:
                    pass  # Skip if out of bounds

    def draw_food(self):
        """Draw the food"""
        y, x = self.food
        if 0 <= y < self.height and 0 <= x < self.width:
            try:
                self.stdscr.addch(y, x, '*', curses.color_pair(2) | curses.A_BOLD)
            except curses.error:
                pass  # Skip if out of bounds

    def draw_score(self):
        """Draw the score"""
        score_text = f"Score: {self.score}"
        if self.width > len(score_text) + 2:
            try:
                self.stdscr.addstr(0, 2, score_text, curses.color_pair(3))
            except curses.error:
                pass  # Skip if out of bounds

    def draw_game_over(self):
        """Draw game over screen"""
        game_over_text = "GAME OVER!"
        restart_text = "Press R to restart or Q to quit"
        
        y_center = self.height // 2
        x_center = self.width // 2
        
        if (y_center - 1 >= 0 and y_center - 1 < self.height and 
            x_center - len(game_over_text) // 2 >= 0 and 
            x_center + len(game_over_text) // 2 < self.width):
            try:
                self.stdscr.addstr(y_center - 1, x_center - len(game_over_text) // 2, 
                                  game_over_text, curses.color_pair(2) | curses.A_BOLD)
            except curses.error:
                pass
        
        if (y_center >= 0 and y_center < self.height and 
            x_center - len(restart_text) // 2 >= 0 and 
            x_center + len(restart_text) // 2 < self.width):
            try:
                self.stdscr.addstr(y_center, x_center - len(restart_text) // 2, 
                                  restart_text, curses.color_pair(3))
            except curses.error:
                pass

    def move_snake(self):
        """Move the snake in current direction"""
        head_y, head_x = self.snake[0]
        
        if self.direction == curses.KEY_UP:
            new_head = (head_y - 1, head_x)
        elif self.direction == curses.KEY_DOWN:
            new_head = (head_y + 1, head_x)
        elif self.direction == curses.KEY_LEFT:
            new_head = (head_y, head_x - 1)
        elif self.direction == curses.KEY_RIGHT:
            new_head = (head_y, head_x + 1)
        
        return new_head

    def check_collision(self, new_head):
        """Check if snake collided with walls or itself"""
        y, x = new_head
        
        # Wall collision
        if y <= 0 or y >= self.height - 1 or x <= 0 or x >= self.width - 1:
            return True
        
        # Self collision
        if new_head in self.snake:
            return True
        
        return False

    def update_game(self):
        """Update game state"""
        if self.game_over:
            return
            
        new_head = self.move_snake()
        
        # Check collision
        if self.check_collision(new_head):
            self.game_over = True
            return
        
        # Add new head
        self.snake.insert(0, new_head)
        
        # Check if food eaten
        if new_head == self.food:
            self.score += 1
            self.food = self.generate_food()
        else:
            # Remove tail if no food eaten
            self.snake.pop()

    def handle_input(self):
        """Handle user input"""
        try:
            key = self.stdscr.getch()
            
            if self.game_over:
                if key == ord('r') or key == ord('R'):
                    self.restart_game()
                elif key == ord('q') or key == ord('Q'):
                    return False
                return True
            
            # Change direction (prevent reverse direction)
            if key == curses.KEY_UP and self.direction != curses.KEY_DOWN:
                self.direction = curses.KEY_UP
            elif key == curses.KEY_DOWN and self.direction != curses.KEY_UP:
                self.direction = curses.KEY_DOWN
            elif key == curses.KEY_LEFT and self.direction != curses.KEY_RIGHT:
                self.direction = curses.KEY_LEFT
            elif key == curses.KEY_RIGHT and self.direction != curses.KEY_LEFT:
                self.direction = curses.KEY_RIGHT
            elif key == ord('q') or key == ord('Q'):
                return False
                
        except curses.error:
            pass  # No input available
        
        return True

    def restart_game(self):
        """Restart the game"""
        self.snake = [(self.height // 2, self.width // 2)]
        self.direction = curses.KEY_RIGHT
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False

    def draw_instructions(self):
        """Draw game instructions"""
        instructions = [
            "Use arrow keys to move",
            "Press Q to quit",
            "Eat * to grow and score!"
        ]
        
        start_y = self.height - len(instructions) - 1
        for i, instruction in enumerate(instructions):
            y_pos = start_y + i
            if (y_pos >= 0 and y_pos < self.height and 
                2 + len(instruction) < self.width):
                try:
                    self.stdscr.addstr(y_pos, 2, instruction, curses.color_pair(3))
                except curses.error:
                    pass  # Skip if out of bounds

    def run(self):
        """Main game loop"""
        while True:
            # Clear screen
            self.stdscr.clear()
            
            # Draw everything
            self.draw_border()
            self.draw_snake()
            self.draw_food()
            self.draw_score()
            
            if self.game_over:
                self.draw_game_over()
            else:
                self.draw_instructions()
            
            # Refresh screen
            self.stdscr.refresh()
            
            # Handle input
            if not self.handle_input():
                break
            
            # Update game
            self.update_game()

def main(stdscr):
    """Main function to run the game"""
    game = SnakeGame(stdscr)
    game.run()

if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        print("\nGame interrupted by user")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        print("Thanks for playing Snake!")

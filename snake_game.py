import tkinter as tk
import random

# -----------------------------
# WINDOW & CANVAS SETUP
# -----------------------------
W, H = 300, 300   # Window size
cell = 20         # Snake block size

root = tk.Tk()
root.title("Snake Game - Phone Version")

# Create the canvas (where snake + food will appear)
canvas = tk.Canvas(root, width=W, height=H, bg='black')
canvas.pack()

# -----------------------------
# SCORE
# -----------------------------
score = 0
# Display score at top-left corner
score_text = canvas.create_text(5, 5, fill="white", text="Score: 0", anchor="nw", font=("Arial",12,"bold"))

# -----------------------------
# SNAKE SETUP
# -----------------------------
snake = []          # list of snake segments coordinates
snake_squares = []  # list of canvas rectangle objects
dx, dy = 0, 0       # initial movement direction
food = None
move_loop = None    # to keep track of after loop

# -----------------------------
# FOOD
# -----------------------------
def create_food():
    # Random position for food on grid
    x = random.randint(0, (W-cell)//cell) * cell
    y = random.randint(0, (H-cell)//cell) * cell
    return canvas.create_rectangle(x, y, x+cell, y+cell, fill='red', outline='')

# -----------------------------
# DIRECTION CONTROL (BUTTONS)
# -----------------------------
def set_dir(new_dx, new_dy):
    global dx, dy
    # prevent snake from going opposite (so it doesn't die instantly)
    if (dx, dy) == (-new_dx, -new_dy):
        return
    dx, dy = new_dx, new_dy

# Frame for mobile-friendly buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

# Up / Left / Down / Right buttons
tk.Button(btn_frame, text="↑", width=5, command=lambda: set_dir(0, -cell)).grid(row=0, column=1)
tk.Button(btn_frame, text="←", width=5, command=lambda: set_dir(-cell, 0)).grid(row=1, column=0)
tk.Button(btn_frame, text="↓", width=5, command=lambda: set_dir(0, cell)).grid(row=1, column=1)
tk.Button(btn_frame, text="→", width=5, command=lambda: set_dir(cell, 0)).grid(row=1, column=2)

# -----------------------------
# GAME OVER FUNCTION
# -----------------------------
def game_over():
    global move_loop
    # Stop the game loop
    if move_loop:
        root.after_cancel(move_loop)
    # Display Game Over text
    canvas.create_text(W//2, H//2, text="GAME OVER", fill="red", font=("Arial",20,"bold"))
    # Add a restart button
    restart_btn = tk.Button(root, text="Restart", command=restart_game)
    restart_btn.pack()

# -----------------------------
# MOVE SNAKE FUNCTION
# -----------------------------
def move_snake():
    global snake, snake_squares, food, score, move_loop
    if dx == 0 and dy == 0:
        # If no direction selected yet, keep waiting
        move_loop = root.after(150, move_snake)
        return

    # Calculate new head position
    head_x, head_y = snake[0]
    new_head = (head_x + dx, head_y + dy)

    # -------------------------
    # COLLISION CHECKS
    # -------------------------
    # Wall collision
    if new_head[0] < 0 or new_head[0] >= W or new_head[1] < 0 or new_head[1] >= H:
        game_over()
        return
    # Self collision
    if new_head in snake:
        game_over()
        return

    # Add new head to snake list
    snake = [new_head] + snake

    # -------------------------
    # FOOD EATING CHECK
    # -------------------------
    food_coords = canvas.coords(food)
    hx0, hy0, hx1, hy1 = canvas.coords(snake_squares[0])
    fx0, fy0, fx1, fy1 = food_coords

    # Check overlap instead of exact match
    if hx1 > fx0 and hx0 < fx1 and hy1 > fy0 and hy0 < fy1:
        score += 10
        canvas.itemconfigure(score_text, text=f"Score: {score}")
        canvas.delete(food)
        food = create_food()
    else:
        # Remove tail (snake moves forward)
        tail = snake.pop()
        canvas.delete(snake_squares[-1])
        snake_squares = snake_squares[:-1]

    # Draw new head
    x, y = new_head
    new_square = canvas.create_rectangle(x, y, x+cell, y+cell, fill='lime', outline='')
    snake_squares = [new_square] + snake_squares

    # Repeat the loop
    move_loop = root.after(150, move_snake)

# -----------------------------
# START & RESTART GAME
# -----------------------------
def start_game():
    global snake, snake_squares, food, score, dx, dy
    # Clear canvas
    canvas.delete("all")
    score = 0
    dx, dy = 0, 0
    # Redraw score text
    global score_text
    score_text = canvas.create_text(5, 5, fill="white", text="Score: 0", anchor="nw", font=("Arial",12,"bold"))
    # Reset snake
    snake[:] = [(W//2, H//2)]
    snake_squares[:] = []
    new_square = canvas.create_rectangle(snake[0][0], snake[0][1], snake[0][0]+cell, snake[0][1]+cell, fill='lime', outline='')
    snake_squares.append(new_square)
    # Create food
    global food
    food = create_food()
    # Start moving
    move_snake()

def restart_game():
    # Remove the restart button
    for widget in root.pack_slaves():
        if isinstance(widget, tk.Button) and widget.cget("text") == "Restart":
            widget.destroy()
    start_game()

# Start the game for the first time
start_game()
root.mainloop()
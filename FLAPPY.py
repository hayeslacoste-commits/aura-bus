# Flappy Bird for TI-84 Plus CE Python / TI-84 Evo
import ti_draw as draw
import ti_system as system
import time
import random

# Initialize game variables
screen_width = 320
screen_height = 212

bird_x = 50
bird_y = 100
bird_radius = 6
gravity = 1.2
velocity = 0
flap_strength = -5.5

pipe_x = 320
pipe_width = 30
pipe_gap = 65
pipe_speed = 4
min_pipe_height = 20
max_pipe_height = screen_height - pipe_gap - min_pipe_height
pipe_height = random.randint(min_pipe_height, max_pipe_height)

score = 0
game_running = True

# Main game loop
while game_running:
    # 1. Handle Input (Press 4 or Up Arrow to jump depending on OS version, or any key)
    # get_key() returns a key code.

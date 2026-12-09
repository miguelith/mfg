from pathlib import Path

import pygame

# Screen Settings
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# Assets Location
ASSETS = Path(__file__).parent / "assets"

# Game UI
UI_DIR = str(ASSETS / "ui")
MENU_FILENAME = "menu.png"
GAME_OVER_FILENAME = "game_over.png"
# Parallax
PARALLAX_DIR = str(ASSETS / "bg")
PARALLAX_LAYER_1_FILENAME = "parallax_1.png"
PARALLAX_LAYER_2_FILENAME = "parallax_2.png"
PARALLAX_LAYER_3_FILENAME = "parallax_3.png"
PARALLAX_LAYER_1_SPEED = 240
PARALLAX_LAYER_2_SPEED = 120
PARALLAX_LAYER_3_SPEED = 40

# Player
PLAYER_DIR = str(ASSETS / "player")
PLAYER_RUN_PATTERN = "run_*.png"
PLAYER_JUMP_PATTERN = "jump_*.png"
PLAYER_FRAME_DURATION = 0.1

# Obstacles
OBSTACLE_DIR = str(ASSETS / "obstacles")
OBSTACLE_ROCK_FILENAME = "rock.png"
OBSTACLE_LOG_FILENAME = "log.png"
OBSTACLE_TYPES = [OBSTACLE_ROCK_FILENAME, OBSTACLE_LOG_FILENAME]
OBSTACLE_MIN_INTERVAL = 1.2
OBSTACLE_MAX_INTERVAL = 2.5

# Platform
PLATFORM_FILENAME = "platform.png"
PLATFORM_POSITION = pygame.Vector2(0, SCREEN_HEIGHT * 0.75)
PLATFORM_SPEED = 400

# Physics
PLAYER_JUMP_STRENGTH = 1500
GRAVITY = 98

# Jump Key Swap Mechanics
JUMP_KEYS = [
    pygame.K_1,
    pygame.K_2,
    pygame.K_3,
    pygame.K_4,
    pygame.K_5,
    pygame.K_6,
    pygame.K_7,
    pygame.K_8,
    pygame.K_9,
    pygame.K_0,
    pygame.K_MINUS,
    pygame.K_EQUALS,
    pygame.K_BACKSPACE,
    pygame.K_TAB,
    pygame.K_q,
    pygame.K_w,
    pygame.K_e,
    pygame.K_r,
    pygame.K_t,
    pygame.K_y,
    pygame.K_u,
    pygame.K_i,
    pygame.K_o,
    pygame.K_p,
    pygame.K_LEFTBRACKET,
    pygame.K_RIGHTBRACKET,
    pygame.K_BACKSLASH,
    pygame.K_CAPSLOCK,
    pygame.K_a,
    pygame.K_s,
    pygame.K_d,
    pygame.K_f,
    pygame.K_g,
    pygame.K_h,
    pygame.K_j,
    pygame.K_k,
    pygame.K_l,
    pygame.K_SEMICOLON,
    pygame.K_QUOTE,
    pygame.K_RETURN,
    pygame.K_z,
    pygame.K_x,
    pygame.K_c,
    pygame.K_v,
    pygame.K_b,
    pygame.K_n,
    pygame.K_m,
    pygame.K_COMMA,
    pygame.K_PERIOD,
    pygame.K_SLASH,
    pygame.K_LSHIFT,
    pygame.K_RSHIFT,
    pygame.K_LCTRL,
    pygame.K_RCTRL,
    pygame.K_LSUPER,
    # pygame.K_RSUPER,
    pygame.K_SPACE,
    pygame.K_LALT,
    pygame.K_RALT,
    # pygame.K_PRINTSCREEN,
]

import os
import random
from enum import Enum

import pygame

from config import (
    FONT_COLOR,
    FONT_SIZE,
    GAME_INFO_FILENAME,
    GAME_OVER_FILENAME,
    INITIAL_OBSTACLE_SPEED,
    INITIAL_PARALLAX_LAYER_1_SPEED,
    INITIAL_PARALLAX_LAYER_2_SPEED,
    INITIAL_PARALLAX_LAYER_3_SPEED,
    INITIAL_PLATFORM_SPEED,
    MENU_FILENAME,
    OBSTACLE_MAX_INTERVAL,
    OBSTACLE_MIN_INTERVAL,
    OBSTACLE_SPAWN_LOC_X,
    OBSTACLE_TYPES,
    PARALLAX_LAYER_1_FILENAME,
    PARALLAX_LAYER_2_FILENAME,
    PARALLAX_LAYER_3_FILENAME,
    PLATFORM_FILENAME,
    PLATFORM_POSITION,
    UI_DIR,
)
from entities import Obstacle, Parallax, Player


class GameState(Enum):
    MENU = 0
    PLAYING = 1
    GAME_OVER = 2


class Game:
    def __init__(self) -> None:
        self.state = GameState.MENU
        self.score = 0.0
        self.prev_score = 0.0
        self.spawn_timer = 0.0
        self.next_spawn = random.uniform(OBSTACLE_MIN_INTERVAL, OBSTACLE_MAX_INTERVAL)
        self.score_text = pygame.font.Font(None, FONT_SIZE)
        self.score_text_surface = self.score_text.render(
            f"Score: {int(self.score)}", False, FONT_COLOR
        )

        # UI
        self.menu_ui = pygame.image.load(os.path.join(UI_DIR, MENU_FILENAME)).convert()
        self.game_info_ui = pygame.image.load(
            os.path.join(UI_DIR, GAME_INFO_FILENAME)
        ).convert_alpha()
        self.game_over_ui = pygame.image.load(
            os.path.join(UI_DIR, GAME_OVER_FILENAME)
        ).convert()

        # Groups
        self.updatables = pygame.sprite.Group()
        self.drawables = pygame.sprite.Group()
        self.obstacles = pygame.sprite.Group()

        # Spawner
        self.platform = Parallax(
            PLATFORM_FILENAME, PLATFORM_POSITION, INITIAL_PLATFORM_SPEED, self
        )
        self.parrallax_bgs = [
            Parallax(
                PARALLAX_LAYER_3_FILENAME,
                pygame.Vector2(0, 0),
                INITIAL_PARALLAX_LAYER_3_SPEED,
                self,
            ),
            Parallax(
                PARALLAX_LAYER_2_FILENAME,
                pygame.Vector2(0, 0),
                INITIAL_PARALLAX_LAYER_2_SPEED,
                self,
            ),
            Parallax(
                PARALLAX_LAYER_1_FILENAME,
                pygame.Vector2(0, 0),
                INITIAL_PARALLAX_LAYER_1_SPEED,
                self,
            ),
            self.platform,
        ]
        self.player = Player(
            self.platform.rect1.midtop, self.updatables, self.drawables
        )
        self.game_state = GameState.MENU

    def update(self, dt):
        self.prev_score = self.score
        self.score += dt
        if int(self.score) > int(self.prev_score):
            self.prev_score = self.score
            self.score_text_surface = self.score_text.render(
                f"Score: {int(self.score)}", False, FONT_COLOR
            )
        self.spawn_obstacles(dt)

    def spawn_obstacles(self, dt):
        self.spawn_timer += dt
        if self.spawn_timer >= self.next_spawn:
            self.spawn_timer = 0.0
            self.next_spawn = random.uniform(
                OBSTACLE_MIN_INTERVAL, OBSTACLE_MAX_INTERVAL
            )
            Obstacle(
                random.choice(OBSTACLE_TYPES),
                pygame.Vector2(OBSTACLE_SPAWN_LOC_X, self.platform.rect1.top),
                INITIAL_OBSTACLE_SPEED,
                self,
                self.updatables,
                self.drawables,
                self.obstacles,
            )

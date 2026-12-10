import random
from enum import Enum

import pygame

from config import (
    OBSTACLE_MAX_INTERVAL,
    OBSTACLE_MIN_INTERVAL,
    OBSTACLE_TYPES,
    PARALLAX_LAYER_1_FILENAME,
    PARALLAX_LAYER_1_SPEED,
    PARALLAX_LAYER_2_FILENAME,
    PARALLAX_LAYER_2_SPEED,
    PARALLAX_LAYER_3_FILENAME,
    PARALLAX_LAYER_3_SPEED,
    PLATFORM_FILENAME,
    PLATFORM_POSITION,
    PLATFORM_SPEED,
    SCREEN_WIDTH,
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
        self.spawn_timer = 0.0
        self.next_spawn = random.uniform(OBSTACLE_MIN_INTERVAL, OBSTACLE_MAX_INTERVAL)

        # Groups
        self.updatables = pygame.sprite.Group()
        self.drawables = pygame.sprite.Group()
        self.obstacles = pygame.sprite.Group()

        # Spawner
        self.platform = Parallax(PLATFORM_FILENAME, PLATFORM_POSITION, PLATFORM_SPEED)
        self.parrallax_bgs = [
            Parallax(
                PARALLAX_LAYER_3_FILENAME, pygame.Vector2(0, 0), PARALLAX_LAYER_3_SPEED
            ),
            Parallax(
                PARALLAX_LAYER_2_FILENAME, pygame.Vector2(0, 0), PARALLAX_LAYER_2_SPEED
            ),
            Parallax(
                PARALLAX_LAYER_1_FILENAME, pygame.Vector2(0, 0), PARALLAX_LAYER_1_SPEED
            ),
            self.platform,
        ]
        self.player = Player(
            self.platform.rect1.midtop, self.updatables, self.drawables
        )
        self.game_state = GameState.MENU

    def update(self, dt):
        self.score += dt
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
                pygame.Vector2(SCREEN_WIDTH + 64, self.platform.rect1.top),
                400,
                self.updatables,
                self.drawables,
                self.obstacles,
            )

    def render_score(self):
        return pygame.font.Font(None, 48).render(f"{self.score:.2f}", False, "black")

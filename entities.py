import glob
import os
import random
from enum import Enum

import pygame

from config import (
    AUDIO_DIR,
    DIFFICULTY_INCREASE_RATE,
    FONT_COLOR,
    FONT_SIZE,
    GRAVITY,
    JUMP_AUDIO_FILENAME,
    JUMP_KEYS,
    OBSTACLE_DIR,
    PARALLAX_DIR,
    PLATFORM_POSITION,
    PLAYER_DIR,
    PLAYER_FRAME_DURATION,
    PLAYER_JUMP_STRENGTH,
    PLAYER_RUN_PATTERN,
)


class PlayerState(Enum):
    RUNNING = 1
    JUMPING = 2


class Player(pygame.sprite.Sprite):
    def __init__(self, pos, *group):
        super().__init__()
        self.add(*group)

        # Animations
        self.run_frames = [
            pygame.image.load(frame)
            for frame in sorted(glob.glob(os.path.join(PLAYER_DIR, PLAYER_RUN_PATTERN)))
        ]
        self.rect = self.run_frames[0].get_frect(midbottom=pos)
        self.jump_frames = [
            pygame.image.load(frame).convert_alpha()
            for frame in sorted(glob.glob(os.path.join(PLAYER_DIR, PLAYER_RUN_PATTERN)))
        ]
        self.run_frames = [f.convert_alpha() for f in self.run_frames]
        self.state = PlayerState.RUNNING
        self.frame_timer = 0
        self.frame_index = 0
        self.image = self.run_frames[self.frame_index]
        self.jump_key = random.choice(JUMP_KEYS)
        self.jump_key_text = pygame.font.Font(None, FONT_SIZE)
        self.jump_key_text_surface = self.jump_key_text.render(
            f"{pygame.key.name(self.jump_key)}".upper(), False, FONT_COLOR
        )

        # Physics
        self.vy = 0
        self.on_platform = True
        self.jump_audio = pygame.mixer.Sound(
            os.path.join(AUDIO_DIR, JUMP_AUDIO_FILENAME)
        )

    def update(self, dt):
        frames = None
        match self.state:
            case PlayerState.RUNNING:
                frames = self.run_frames
            case PlayerState.JUMPING:
                frames = self.jump_frames
            case _:
                raise ValueError(f"Invalid player state: {self.state}")

        self.frame_timer += dt
        if self.frame_timer > PLAYER_FRAME_DURATION:
            self.frame_index = (self.frame_index + 1) % len(frames)
            self.frame_timer = 0
        self.image = frames[self.frame_index]

        keys = pygame.key.get_pressed()
        if keys[self.jump_key] and self.on_platform:
            rand_key = random.choice(JUMP_KEYS)
            while rand_key == self.jump_key:
                rand_key = random.choice(JUMP_KEYS)
            self.jump_key = rand_key
            self.jump_key_text_surface = self.jump_key_text.render(
                f"{pygame.key.name(self.jump_key)}".upper(),
                False,
                FONT_COLOR,
            )
            self.vy += -PLAYER_JUMP_STRENGTH
            self.on_platform = False
            self.state = PlayerState.JUMPING
            self.frame_index = 0
            self.frame_timer = 0
            self.jump_audio.play()

        self.vy += GRAVITY
        if self.rect:
            self.rect.y += self.vy * dt
        if self.rect and self.rect.bottom > PLATFORM_POSITION.y:
            if not self.on_platform:
                self.state = PlayerState.RUNNING
                self.frame_index = 0
                self.frame_timer = 0
                self.on_platform = True
            self.vy = 0
            self.rect.bottom = PLATFORM_POSITION.y


class Parallax:
    def __init__(self, filename: str, pos: pygame.Vector2, speed: float, game):
        self.image = pygame.image.load(
            os.path.join(PARALLAX_DIR, filename)
        ).convert_alpha()
        self.rect1 = self.image.get_frect(topleft=pos)
        self.rect2 = self.image.get_frect(topleft=self.rect1.topright)
        self.initial_speed = speed
        self.speed = speed
        self.game = game

    def update(self, dt):
        self.speed = self.initial_speed + (
            self.initial_speed * DIFFICULTY_INCREASE_RATE * self.game.score
        )
        self.rect1.x += -self.speed * dt
        self.rect2.x += -self.speed * dt
        if self.rect1.right < 0:
            self.rect1.topleft = self.rect2.topright
        if self.rect2.right < 0:
            self.rect2.topleft = self.rect1.topright

    def draw(self, screen):
        screen.blit(self.image, self.rect1)
        screen.blit(self.image, self.rect2)


class Obstacle(pygame.sprite.Sprite):
    def __init__(
        self, filename: str, pos: pygame.Vector2, initial_vx: float, game, *group
    ):
        super().__init__()
        self.add(*group)
        self.image = pygame.image.load(
            os.path.join(OBSTACLE_DIR, filename)
        ).convert_alpha()
        self.rect: pygame.FRect = self.image.get_frect(midbottom=pos)
        self.initial_vx = initial_vx
        self.vx = initial_vx
        self.game = game

    def update(self, dt):
        self.vx = self.initial_vx + (
            self.initial_vx * DIFFICULTY_INCREASE_RATE * self.game.score
        )
        self.rect.x += -self.vx * dt
        if self.rect.right < 0:
            self.kill()

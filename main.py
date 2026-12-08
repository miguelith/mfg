import random

import pygame

from config import (
    FPS,
    JUMP_KEY_SWAP_CD,
    JUMP_KEYS,
    PARALLAX_LAYER_1_FILENAME,
    PARALLAX_LAYER_1_SPEED,
    PARALLAX_LAYER_2_FILENAME,
    PARALLAX_LAYER_2_SPEED,
    PARALLAX_LAYER_3_FILENAME,
    PARALLAX_LAYER_3_SPEED,
    PLATFORM_POSITION,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from entities import Parallax, Platform, Player

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

# game state
swap_jump_key_counter = 0
jump_key = random.choice(JUMP_KEYS)

# Groups
updatables = pygame.sprite.Group()
drawables = pygame.sprite.Group()

# Spawner
parrallax_bgs = [
    Parallax(PARALLAX_LAYER_3_FILENAME, PARALLAX_LAYER_3_SPEED),
    Parallax(PARALLAX_LAYER_2_FILENAME, PARALLAX_LAYER_2_SPEED),
    Parallax(PARALLAX_LAYER_1_FILENAME, PARALLAX_LAYER_1_SPEED),
]
platform = Platform(PLATFORM_POSITION, updatables, drawables)
player = Player(platform, jump_key, platform.rect.midtop, updatables, drawables)

# font
text = pygame.font.Font(None, 48)
text_surface = text.render(
    f"JUMP_KEYS: {pygame.key.name(jump_key)}", False, "black", "white"
)

while running:
    dt = clock.tick(FPS) / 1000

    # Random Jump Key
    swap_jump_key_counter += dt
    if swap_jump_key_counter > JUMP_KEY_SWAP_CD:
        jump_key = random.choice(JUMP_KEYS)
        player.jump_key = jump_key
        text_surface = text.render(
            f"JUMP_KEYS: {pygame.key.name(jump_key)}", False, "black", "white"
        )
        swap_jump_key_counter = 0

    # updates
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    for parallax_bg in parrallax_bgs:
        parallax_bg.update(dt)
    updatables.update(dt)

    # draw
    screen.fill("#fd7c72")
    for parallax_bg in parrallax_bgs:
        parallax_bg.draw(screen)
    drawables.draw(screen)
    screen.blit(text_surface, (0, 0))

    pygame.display.flip()

pygame.quit()

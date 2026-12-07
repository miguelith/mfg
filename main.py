import random

import pygame

from config import (
    FPS,
    JUMP_KEYS,
    PLATFORM_POSITION,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from entities import Platform, Player

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

# Groups
updatables = pygame.sprite.Group()
drawables = pygame.sprite.Group()

# Spawner
platform = Platform(PLATFORM_POSITION, updatables, drawables)
if platform.rect:
    player = Player(platform, platform.rect.midtop, updatables, drawables)

# game state
swap_jump_key_counter = 0
jump_key = random.choice(JUMP_KEYS)

# font
text = pygame.font.Font(None, 48)
text_surface = text.render(
    f"JUMP_KEYS: {pygame.key.name(jump_key)}", False, "black", "white"
)

while running:
    dt = clock.tick(FPS) / 1000

    # Random Jump Key
    # swap_jump_key_counter += dt
    # if swap_jump_key_counter > JUMP_KEY_SWAP_CD:
    #     jump_key = random.choice(JUMP_KEYS)
    #     text_surface = text.render(
    #         f"JUMP_KEYS: {pygame.key.name(jump_key)}", False, "black", "white"
    #     )
    #     swap_jump_key_counter = 0

    # updates
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    updatables.update(dt)

    # draw
    screen.fill("#fd7c72")
    drawables.draw(screen)

    pygame.display.flip()

pygame.quit()

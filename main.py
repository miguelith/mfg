import random

import pygame

from config import (
    FPS,
    GRAVITY,
    JUMP_KEY_SWAP_CD,
    JUMP_KEYS,
    PLAYER_JUMP_STRENGTH,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

# Reminder
# FRect (x, y, width, height)

# platform
platform = pygame.FRect(0, SCREEN_HEIGHT * 0.75, SCREEN_WIDTH, SCREEN_HEIGHT * 0.25)

# player state
player = pygame.FRect(0, 0, 64, 64)
player.midbottom = platform.midtop
vy = 0
on_ground = True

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
    swap_jump_key_counter += dt
    if swap_jump_key_counter > JUMP_KEY_SWAP_CD:
        jump_key = random.choice(JUMP_KEYS)
        text_surface = text.render(
            f"JUMP_KEYS: {pygame.key.name(jump_key)}", False, "black", "white"
        )
        swap_jump_key_counter = 0

    # event handlers
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[jump_key] and on_ground:
        vy += -PLAYER_JUMP_STRENGTH
        on_ground = False

    # update
    vy += GRAVITY
    player.y += vy * dt
    if player.colliderect(platform):
        on_ground = True
        vy = 0
        player.bottom = platform.top

    # draw
    screen.fill("#fd7c72")
    screen.blit(text_surface, (0, 0))
    pygame.draw.rect(screen, "red", player)
    pygame.draw.rect(screen, "gray", platform)

    pygame.display.flip()

pygame.quit()

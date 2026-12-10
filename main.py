import os

import pygame

from config import (
    FPS,
    GAME_OVER_FILENAME,
    MENU_FILENAME,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    UI_DIR,
)
from game import Game, GameState

# Start
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

game = Game()
while running:
    dt = clock.tick(FPS) / 1000

    # updates
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and (
            game.state == GameState.MENU or game.state == GameState.GAME_OVER
        ):
            if event.key == pygame.K_y:
                game = Game()
                game.state = GameState.PLAYING
            elif event.key == pygame.K_n:
                game.state = GameState.MENU
    if game.state == GameState.PLAYING:
        game.score += dt
        # obstacle Spawner
        game.spawn_obstacles(dt)

        for parallax_bg in game.parrallax_bgs:
            parallax_bg.update(dt)
        for obstacle in game.obstacles:
            if obstacle.rect.colliderect(game.player.rect):
                game.state = GameState.GAME_OVER
        game.updatables.update(dt)

    # draw
    screen.fill("#fd7c72")
    match game.state:
        case GameState.PLAYING:
            for parallax_bg in game.parrallax_bgs:
                parallax_bg.draw(screen)
            game.drawables.draw(screen)
            screen.blit(game.player.jump_key_text_surface, (0, 0))
            screen.blit(game.render_score(), (0, 64))
        case GameState.MENU:
            screen.blit(
                pygame.image.load(os.path.join(UI_DIR, MENU_FILENAME)).convert()
            )
        case GameState.GAME_OVER:
            screen.blit(
                pygame.image.load(os.path.join(UI_DIR, GAME_OVER_FILENAME)).convert()
            )
            screen.blit(game.render_score(), (0, 64))

    pygame.display.flip()

pygame.quit()

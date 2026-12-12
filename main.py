import os

import pygame

from config import (
    AUDIO_DIR,
    BASE_BG_COLOR,
    BGM_AUDIO_FILENAME,
    FPS,
    JUMP_KEY_TEXT_LOC,
    SCORE_TEXT_LOC,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from game import Game, GameState

# Start
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

game = Game()

import pygame

pygame.mixer.init()
pygame.mixer.music.load(os.path.join(AUDIO_DIR, BGM_AUDIO_FILENAME))
pygame.mixer.music.play(loops=-1)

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
        game.update(dt)

        for parallax_bg in game.parrallax_bgs:
            parallax_bg.update(dt)
        for obstacle in game.obstacles:
            if obstacle.rect.colliderect(game.player.rect):
                game.state = GameState.GAME_OVER
        game.updatables.update(dt)

    # draw
    screen.fill(BASE_BG_COLOR)
    match game.state:
        case GameState.PLAYING:
            for parallax_bg in game.parrallax_bgs:
                parallax_bg.draw(screen)
            game.drawables.draw(screen)
            screen.blit(game.game_info_ui)
            screen.blit(
                game.player.jump_key_text_surface,
                game.player.jump_key_text_surface.get_frect(
                    midbottom=JUMP_KEY_TEXT_LOC
                ),
            )
            screen.blit(
                game.score_text_surface,
                game.score_text_surface.get_frect(midtop=SCORE_TEXT_LOC),
            )
        case GameState.MENU:
            screen.blit(game.menu_ui)
        case GameState.GAME_OVER:
            screen.blit(
                game.game_over_ui,
            )
            screen.blit(
                game.score_text_surface,
                game.score_text_surface.get_frect(midtop=SCORE_TEXT_LOC),
            )

    pygame.display.flip()

pygame.quit()

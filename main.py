import pygame

from config import (
    FPS,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from gamestate import Game, GameState

# Start
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True

game = Game()
game_state = GameState.MENU
while running:
    dt = clock.tick(FPS) / 1000

    # updates
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and (
            game_state == GameState.MENU or game_state == GameState.GAME_OVER
        ):
            if event.key == pygame.K_y:
                game = Game()
                game_state = GameState.PLAYING
            elif event.key == pygame.K_n:
                running = False
    if game_state == GameState.PLAYING:
        # obstacle Spawner
        game.spawn_obstacles(dt)

        for parallax_bg in game.parrallax_bgs:
            parallax_bg.update(dt)
        for obstacle in game.obstacles:
            if obstacle.rect.colliderect(game.player.rect):
                game_state = GameState.GAME_OVER
        game.updatables.update(dt)

    # draw
    screen.fill("#fd7c72")
    match game_state:
        case GameState.PLAYING:
            for parallax_bg in game.parrallax_bgs:
                parallax_bg.draw(screen)
            game.drawables.draw(screen)
            screen.blit(game.player.jump_key_text_surface, (0, 0))
        case GameState.MENU:
            screen.fill("green")
        case GameState.GAME_OVER:
            screen.fill("red")

    pygame.display.flip()

pygame.quit()

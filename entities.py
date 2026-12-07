import os

import pygame

from config import PLATFORM_DIR, PLATFORM_FILENAME


class Platform(pygame.sprite.Sprite):
    def __init__(self, pos, *group):
        super().__init__()
        self.add(*group)
        self.image = pygame.image.load(os.path.join(PLATFORM_DIR, PLATFORM_FILENAME))
        self.rect = self.image.get_frect(topleft=pos)

        self.image.convert_alpha()

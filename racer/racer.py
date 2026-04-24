import pygame, sys
from pygame.locals import *
import random, time

# Инициализация
pygame.init()

# Константы
FPS = 60
FramePerSec = pygame.time.Clock()

# Цвета
BLUE  = (0, 0, 255)
RED   = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GOLD  = (255, 215, 0)

# Переменные игры
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5
SCORE = 0
COIN_SCORE = 0

# Шрифты
font_small = pygame.font.SysFont("Verdana", 20)
game_over_font = pygame.font.SysFont("Verdana", 60)

DISPLAYSURF = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Racer - Smart Coins")

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.Surface((40, 70))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.center = (random.randint(40, SCREEN_WIDTH-40), 0)

    def move(self):
        global SCORE
        self.rect.move_ip(0, SPEED)
        if (self.rect.top > 600):
            SCORE += 1
            self.rect.top = 0
            self.rect.center = (random.randint(40, SCREEN_WIDTH - 40), 0)

class Coin(pygame.sprite.Sprite):
    def __init__(self, enemy):
        super().__init__()
        self.enemy = enemy # Передаем врага, чтобы знать его позицию
        self.image = pygame.Surface((30, 30))
        self.image.fill(GOLD)
        self.rect = self.image.get_rect()
        self.spawn()

    def spawn(self):
        """Создает монетку так, чтобы она не пересекалась с врагом"""
        while True:
            new_x = random.randint(40, SCREEN_WIDTH - 40)
            self.rect.center = (new_x, 0)
            self.rect.top = 0
            # Проверка: если монетка касается врага (self.enemy.rect), выбираем новые координаты
            if not self.rect.colliderect(self.enemy.rect):
                break

    def move(self):
        self.rect.move_ip(0, SPEED)
        if (self.rect.top > 600):
            self.spawn()

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__() 
        self.image = pygame.Surface((40, 70))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.center = (160, 520)
       
    def move(self):
        pressed_keys = pygame.key.get_pressed()
        if self.rect.left > 0:
            if pressed_keys[K_LEFT]:
                self.rect.move_ip(-5, 0)
        if self.rect.right < SCREEN_WIDTH:        
            if pressed_keys[K_RIGHT]:
                self.rect.move_ip(5, 0)

# Создание объектов
E1 = Enemy()
P1 = Player()
C1 = Coin(E1) # Передаем E1 в монетку для проверки столкновений

# Группы спрайтов
enemies = pygame.sprite.Group()
enemies.add(E1)
coins = pygame.sprite.Group()
coins.add(C1)
all_sprites = pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(E1)
all_sprites.add(C1)

# Таймер ускорения
INC_SPEED = pygame.USEREVENT + 1
pygame.time.set_timer(INC_SPEED, 1000)

while True:
    for event in pygame.event.get():
        if event.type == INC_SPEED:
            SPEED += 0.2     
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    DISPLAYSURF.fill(WHITE)
    
    # Отрисовка статистики (Счет, Монеты, Скорость)
    scores = font_small.render(f"Score: {SCORE}", True, BLACK)
    coin_text = font_small.render(f"Coins: {COIN_SCORE}", True, BLACK)
    # Добавляем отображение скорости (округляем до 1 знака)
    speed_text = font_small.render(f"Speed: {round(SPEED, 1)}", True, BLUE)
    
    DISPLAYSURF.blit(scores, (10, 10))
    DISPLAYSURF.blit(speed_text, (10, 35)) # Скорость чуть ниже счета
    DISPLAYSURF.blit(coin_text, (SCREEN_WIDTH - 110, 10))

    # Движение и отрисовка всех объектов
    for entity in all_sprites:
        DISPLAYSURF.blit(entity.image, entity.rect)
        entity.move()

    # Сбор монеток
    if pygame.sprite.spritecollideany(P1, coins):
        COIN_SCORE += 1
        C1.spawn() # Перерождаем монетку с проверкой на "красный объект"

    # Столкновение с врагом
    if pygame.sprite.spritecollideany(P1, enemies):
        DISPLAYSURF.fill(RED)
        msg = game_over_font.render("GAME OVER", True, BLACK)
        DISPLAYSURF.blit(msg, (30, 250))
        pygame.display.update()
        time.sleep(2)
        pygame.quit()
        sys.exit()        
        
    pygame.display.update()
    FramePerSec.tick(FPS)
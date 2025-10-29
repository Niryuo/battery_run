import os
import pickle
import random
import pygame.freetype
import pygame
import sqlite3

pygame.init()
screen = pygame.display.set_mode((930, 500))
pygame.display.set_caption('Бежим бежим бежим')
clock = pygame.time.Clock()
font = pygame.freetype.Font(None, 40)

dino_run_frames = [
    pygame.image.load('чел1.png'),
    pygame.image.load('чел2.png'),
    pygame.image.load('чел3.png'),
    pygame.image.load('чел4.png')
]
dino_run_frames = [pygame.transform.scale(frame, (100, 100)) for frame in dino_run_frames]

cactus_image = pygame.image.load('преt.png')
cactus_image = pygame.transform.scale(cactus_image, (50, 70))

ground_image = pygame.image.load('земля.jpg')
ground_image = pygame.transform.scale(ground_image, (800, 142))

detail_images = [
    pygame.transform.scale(pygame.image.load("деталь.jpg"), (40, 40)),
    pygame.transform.scale(pygame.image.load("деталь2.jpg"), (40, 40)),
    pygame.transform.scale(pygame.image.load("деталь3.jpg"), (40, 40)),
    pygame.transform.scale(pygame.image.load("деталь4.jpg"), (40, 40)),
    pygame.transform.scale(pygame.image.load("деталь5.jpg"), (40, 40)),
    pygame.transform.scale(pygame.image.load("деталь6.jpg"), (40, 40)),
    pygame.transform.scale(pygame.image.load("деталь7.jpg"), (40, 40)),
    pygame.transform.scale(pygame.image.load("деталь8.jpg"), (40, 40)),
    pygame.transform.scale(pygame.image.load("деталь9.jpg"), (40, 40)),
]


ground_group = pygame.sprite.Group()
cactus_group = pygame.sprite.Group()
detail_group = pygame.sprite.Group()

# таймеры событииий
ground_event = pygame.USEREVENT
cactus_event = pygame.USEREVENT + 1
detail_event = pygame.USEREVENT + 2

pygame.time.set_timer(ground_event, 2000)
pygame.time.set_timer(cactus_event, 6000)
pygame.time.set_timer(detail_event, 5000)

game_speed = 3


with open("current_user.txt", "r") as f:
    current_email = f.read().strip()
def update_user_stats(email, new_details, new_score):
    con = sqlite3.connect("users.db")
    cur = con.cursor()

    cur.execute("UPDATE reg_users SET details = COALESCE(details, 0) + ? WHERE email = ?", (new_details, email))
    cur.execute("SELECT record FROM reg_users WHERE email = ?", (email,))
    result = cur.fetchone()
    old_record = result[0] if result and result[0] is not None else 0

    if new_score > old_record:
        cur.execute("UPDATE reg_users SET record = ? WHERE email = ?", (new_score, email))

    con.commit()
    con.close()


def increase_speed():
    global game_speed
    game_speed += 0.5

class Ground(pygame.sprite.Sprite):
    def __init__(self, image, position):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = position

    def update(self):
        self.rect.x -= game_speed
        if self.rect.right < 0:
            self.kill()

class Cactus(pygame.sprite.Sprite):
    def __init__(self, image, position):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = position

    def update(self):
        self.rect.x -= game_speed
        if self.rect.right < 0:
            self.kill()
            dino.score += 1
            increase_speed()

class Detail(pygame.sprite.Sprite):
    def __init__(self, image, position):
        super().__init__()
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = position

    def update(self):
        self.rect.x -= game_speed
        if self.rect.right < 0:
            self.kill()

class Dino():
    def __init__(self, frames, position):
        self.frames = frames
        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = position
        self.y = 0
        self.step = 6
        self.max_jump = 50
        self.in_jump = False
        self.score = 0
        self.game_status = 'Menu'  #начинаем с меню
        self.animation_speed = 0.1
        self.animation_timer = 0
        self.details_collected = 0

    def jump(self):
        if self.in_jump:
            if self.y < self.max_jump:
                self.y += 1
                self.rect.y -= self.step
            elif self.y < self.max_jump * 2:
                self.y += 1
                self.rect.y += self.step
            else:
                self.in_jump = False
                self.y = 0

    def update_animation(self):
        self.animation_timer += self.animation_speed
        if self.animation_timer >= 1:
            self.frame_index = (self.frame_index + 1) % len(self.frames)
            self.image = self.frames[self.frame_index]
            self.animation_timer = 0

    def draw(self):
        screen.blit(self.image, self.rect)

    def save_details(self):
        with open('details.dat', 'wb') as f:
            pickle.dump(self.details_collected, f)

    def load_details(self):
        if os.path.exists('details.dat'):
            with open('details.dat', 'rb') as f:
                return pickle.load(f)
        return 0

    def reset(self):
        self.rect.center = (100, 400)
        self.in_jump = False
        self.score = 0
        self.y = 0
        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.game_status = 'Game'
        cactus_group.empty()
        ground_group.empty()
        detail_group.empty()
        ground_group.add(Ground(ground_image, (300, 450)))
        ground_group.add(Ground(ground_image, (900, 450)))
        global game_speed
        game_speed = 3

dino = Dino(dino_run_frames, (100, 400))
dino.reset()

# Кнопки
def draw_button(text, x, y, w, h):
    pygame.draw.rect(screen, (180, 180, 180), (x, y, w, h))
    pygame.draw.rect(screen, (0, 0, 0), (x, y, w, h), 2)
    font.render_to(screen, (x + 10, y + 10), text, (0, 0, 0))
    return pygame.Rect(x, y, w, h)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            dino.save_details()
            running = False
        if dino.game_status == 'Game':
            if event.type == pygame.KEYDOWN:
                dino.in_jump = True
            if event.type == ground_event:
                ground_group.add(Ground(ground_image, (900, 450)))
            if event.type == cactus_event:
                cactus_group.add(Cactus(cactus_image, (910, 420)))
            if event.type == detail_event:
                random_detail = random.choice(detail_images)
                detail_group.add(Detail(random_detail, (910, random.randint(300, 420))))
        elif dino.game_status == 'Menu':
            if event.type == pygame.MOUSEBUTTONDOWN:
                if restart_button.collidepoint(event.pos):
                    dino.reset()
                elif exit_button.collidepoint(event.pos):
                    dino.save_details()
                    pygame.quit()
                    exit()

    screen.fill((255, 255, 255))

    if dino.game_status == 'Game':
        ground_group.update()
        ground_group.draw(screen)

        cactus_group.update()
        cactus_group.draw(screen)

        detail_group.update()
        detail_group.draw(screen)

        dino.jump()
        dino.update_animation()
        dino.draw()


        for cactus in cactus_group:
            if dino.rect.colliderect(cactus.rect):
                dino.game_status = 'Menu'
                dino.save_details()
        #деталь
        for detail in pygame.sprite.spritecollide(dino, detail_group, True):
            dino.details_collected += 1

        font.render_to(screen, (700, 50), f"Счет: {dino.score}", (0, 0, 0))
        font.render_to(screen, (700, 80), f"Детали: {dino.details_collected}", (0, 0, 0))

    else:
        font.render_to(screen, (250, 150), 'Забег завершен :D', (0, 0, 0))
        font.render_to(screen, (250, 200), f"Собрано деталей: {dino.details_collected}", (0, 0, 0))
        restart_button = draw_button("Начать заново", 250, 270, 300, 50)
        exit_button = draw_button("Выход", 250, 340, 200, 50)

    pygame.display.flip()
    clock.tick(60)

update_user_stats(current_email, dino.details_collected, dino.score)
pygame.quit()
exit()


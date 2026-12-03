import pygame
import random

# Initialise pygame
pygame.init()

# Screen settings
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 400
FONT_SIZE = 36
MOVEMENT_SPEED = 5

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")

# TODO 1: Load and scale background image
background_image = pygame.transform.scale(
    pygame.image.load("pet_bg.jpg"),
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

# Colours
BROWN = (139, 69, 19)
ORANGE = (255, 165, 0)

# TODO 2: Create font
font = pygame.font.SysFont("Arial", FONT_SIZE)


class Pet(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((40, 40))
        self.image.fill(BROWN)

        self.rect = self.image.get_rect()
        self.rect.x = 50
        self.rect.y = SCREEN_HEIGHT // 2

    def move(self, x_change, y_change):
        # TODO 3: Keep pet inside screen
        self.rect.x = max(
            0,
            min(SCREEN_WIDTH - self.rect.width,
                self.rect.x + x_change)
        )

        self.rect.y = max(
            0,
            min(SCREEN_HEIGHT - self.rect.height,
                self.rect.y + y_change)
        )


class Food(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.Surface((25, 25))
        self.image.fill(ORANGE)

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(200, SCREEN_WIDTH - 50)
        self.rect.y = random.randint(50, SCREEN_HEIGHT - 50)


# Create sprites
pet = Pet()
pet_food = Food()

all_sprites = pygame.sprite.Group()
all_sprites.add(pet)
all_sprites.add(pet_food)

food_collected = False

clock = pygame.time.Clock()
running = True

while running:

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not food_collected:

        # TODO 4: Move pet with arrow keys
        keys = pygame.key.get_pressed()

        x_change = (
            keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]
        ) * MOVEMENT_SPEED

        y_change = (
            keys[pygame.K_DOWN] - keys[pygame.K_UP]
        ) * MOVEMENT_SPEED

        pet.move(x_change, y_change)

        # TODO 5: Collision detection
        if pet.rect.colliderect(pet_food.rect):
            all_sprites.remove(pet_food)
            food_collected = True

    # Draw background
    screen.blit(background_image, (0, 0))

    # Draw sprites
    all_sprites.draw(screen)

    if food_collected:

        # TODO 6: Show centred message
        message = font.render(
            "Food Collected!",
            True,
            pygame.Color("black")
        )

        text_x = (SCREEN_WIDTH - message.get_width()) // 2
        text_y = (SCREEN_HEIGHT - message.get_height()) // 2

        screen.blit(message, (text_x, text_y))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
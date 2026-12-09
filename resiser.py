import os
import pygame

screen = pygame.display.set_mode([200, 200])

INPUT_FOLDER = "img/zombaliens/glupglup/e kik"
OUTPUT_FOLDER = "img/zombaliens/glupglup/e kik"

IMAGE_X = 0
IMAGE_Y = 0

pygame.init()

files = [
    file for file in os.listdir(INPUT_FOLDER)
    if file.lower().endswith((".png", ".jpg", ".jpeg", ".bmp"))
]

images = []

max_width = 0
max_height = 0

for file in files:
    path = os.path.join(INPUT_FOLDER, file)
    image = pygame.image.load(path).convert_alpha()

    images.append((file, image))

    max_width = max(max_width, image.get_width())
    max_height = max(max_height, image.get_height())

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

for file, image in images:
    surface = pygame.Surface(
        (max_width, max_height),
        pygame.SRCALPHA
    )

    x = IMAGE_X
    y = max_height - image.get_height() - IMAGE_Y

    surface.blit(image, (x, y))

    output_path = os.path.join(
        OUTPUT_FOLDER,
        os.path.splitext(file)[0] + ".png"
    )

    pygame.image.save(surface, output_path)

pygame.quit()
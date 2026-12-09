import os
import pygame

pygame.init()
screen=pygame.display.set_mode([549,407])
source = "img/zombaliens/glupglup/e kik"
destination = "img/zombaliens/glupglup/TEST E KIK"

color = (74, 137, 89)

xlis=[]

def get_distance(image: pygame.Surface, y: int):
    global xlis
    for x in range(image.get_width()):
        if image.get_at((x, y)).a != 0:
            xlis.append(x)
            return x

    return image.get_width()
# Создаём папку destination, если её нет
os.makedirs(destination, exist_ok=True)

lisimgs=[]

# Проходим по всем файлам в source
for filename in os.listdir(source):

    # Обрабатываем только изображения
    if not filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp")):
        continue

    source_path = os.path.join(source, filename)

    # Загружаем изображение
    image = pygame.image.load(source_path).convert_alpha()

    Y_line=image.get_height()-85

    lisimgs.append(image)
    x=get_distance(image,Y_line)
    pygame.draw.line(image,[255,0,0],[0,Y_line],[x,Y_line],3)

    pygame.image.save(image,"img/zombaliens/glupglup/TEST E KIK/"+filename)

maxlis=max(xlis)
pygame.quit()
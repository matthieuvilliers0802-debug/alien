import os
import pygame

# =========================
# НАСТРОЙКИ
# =========================

dis=pygame.display.set_mode([0,0])

INPUT_FOLDER = "img/zombaliens/glupglup/e kik copy"
OUTPUT_FOLDER = "img/zombaliens/glupglup/e kik"

k = 131/72  # отношение ширины к высоте: width / height


# =========================
# ОСНОВНОЙ КОД
# =========================

pygame.init()

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

files = [
    file for file in os.listdir(INPUT_FOLDER)
    if file.lower().endswith((".png", ".jpg", ".jpeg", ".bmp"))
]

for file in files:
    input_path = os.path.join(INPUT_FOLDER, file)

    image = pygame.image.load(input_path).convert_alpha()

    width = image.get_width()
    height = image.get_height()

    # width / new_height = k
    # => new_height = width / k
    new_height = round(width / k)

    # Мы можем только расширять изображение, но не уменьшать
    

    # Создаем полностью прозрачную поверхность
    result = pygame.Surface(
        (width, new_height),
        pygame.SRCALPHA
    )

    # Сдвигаем исходную картинку вниз.
    # Всё дополнительное пространство оказывается сверху.
    offset_y = new_height - height

    result.blit(image, (0, offset_y))

    # Всегда сохраняем как PNG, чтобы сохранить прозрачность
    filename = os.path.splitext(file)[0] + ".png"
    output_path = os.path.join(OUTPUT_FOLDER, filename)

    pygame.image.save(result, output_path)

    print(
        f"{file}: {width}x{height} -> "
        f"{width}x{new_height}"
    )

pygame.quit()

print("Готово!")
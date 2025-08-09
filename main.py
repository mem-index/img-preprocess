from os import listdir

import cv2
import sys
import numpy as np


def preprocess_image(image_path):
    # Загрузка изображения
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not read image {image_path}")
        sys.exit(1)
    
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))

    img = cv2.bilateralFilter(img, 10, 55, 60)
    # img = cv2.GaussianBlur(img, (5, 5), 0)
    img = cv2.convertScaleAbs(img, alpha=0.5)
    _, mask = cv2.threshold(img, 50, 255, 0)
    img = np.bitwise_and(img, mask)
    img = cv2.convertScaleAbs(img, alpha=2.0)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    orig = img
    return img

    # _, img = cv2.threshold(img, 128, 255, cv2.THRESH_BINARY)

    _, black = cv2.threshold(img, 30, 255, cv2.THRESH_BINARY_INV)
    black = cv2.morphologyEx(black, cv2.MORPH_CLOSE, kernel)
    # return black


    _, white = cv2.threshold(img, 220, 255, cv2.THRESH_BINARY)
    white = cv2.morphologyEx(white, cv2.MORPH_CLOSE, kernel)
    # return white

    img = cv2.bitwise_or(black, white)
    img = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel, iterations=0)
    return img

    bw = np.concatenate((black, white), axis=0)
    ou = np.concatenate((orig, img), axis=0)
    img = np.concatenate((bw, ou), axis=1)

    return img

def extract_text_outline_contrast(image_path):
    # Загрузка и преобразование в HSV
    img = cv2.imread(image_path)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    gs = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # Извлекаем канал насыщенности (S)
    saturation = hsv[:, :, 1]

    # Применяем порог: всё с низкой насыщенностью считаем текстом
    # Можно поэкспериментировать с порогом 30–50
    _, img = cv2.threshold(saturation, 30, 255, cv2.THRESH_BINARY_INV)
    _, mask1 = cv2.threshold(gs, 50, 255, cv2.THRESH_BINARY_INV)
    _, mask2 = cv2.threshold(gs, 220, 255, cv2.THRESH_BINARY)
    mask = np.bitwise_or(mask1, mask2)
    img = np.bitwise_and(img, mask)

    # (опционально) Морфология для сглаживания
    kernel = np.ones((2, 2), np.uint8)
    img = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)

    return img

def main():
    imgs = listdir("img")
    for img in imgs:
        image_path = "img" + "/" + img

        # Предварительная обработка
        processed_img = preprocess_image(image_path)


        cv2.imwrite("res/"+img, processed_img)
        # show(processed_img)

    print(f"done for {len(imgs)} images")
if __name__ == "__main__":
    main()


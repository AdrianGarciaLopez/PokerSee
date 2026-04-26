import pyautogui
import json
import os
import cv2
import numpy as np
from core.vision import ScreenScanner

def calibrate():
    print("--- Poker Oracle AI - Calibrador ---")
    print("Prepara tu mesa de poker en la pantalla.")
    print("Instrucciones: Coloca el ratón sobre el punto solicitado y pulsa ENTER.")
    
    config = {
        "my_hand": [],
        "board": [],
        "pot": None
    }

    # 1. Mi mano (2 cartas)
    for i in range(2):
        input(f"Coloca el ratón sobre la CARTA {i+1} de tu mano y pulsa ENTER...")
        x, y = pyautogui.position()
        config["my_hand"].append({"x": x, "y": y, "w": 40, "h": 60}) # Tamaño estimado

    # 2. Board (5 cartas)
    for i in range(5):
        input(f"Coloca el ratón sobre el espacio de la CARTA {i+1} del board y pulsa ENTER...")
        x, y = pyautogui.position()
        config["board"].append({"x": x, "y": y, "w": 40, "h": 60})

    # 3. Pot
    input(f"Coloca el ratón sobre el número del POT y pulsa ENTER...")
    x, y = pyautogui.position()
    config["pot"] = {"x": x, "y": y, "w": 100, "h": 30}

    with open("config.json", "w") as f:
        json.dump(config, f, indent=4)
    
    print("\n[OK] Calibración guardada en config.json")
    
    # Generar imágenes de referencia para depuración
    scanner = ScreenScanner()
    for i, roi in enumerate(config["my_hand"]):
        region = {'top': roi['y']-10, 'left': roi['x']-10, 'width': roi['w']+20, 'height': roi['h']+20}
        img = scanner.capture_region(region)
        cv2.imwrite(f"assets/ref_hand_{i}.png", img)

if __name__ == "__main__":
    if not os.path.exists("assets"):
        os.makedirs("assets")
    calibrate()

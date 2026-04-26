import cv2
import json
import os
import numpy as np
from core.vision import ScreenScanner, CardDetector

def verify():
    print("Capturando pantalla para verificación...")
    scanner = ScreenScanner()
    detector = CardDetector()
    
    if not os.path.exists("config.json"):
        print("No hay configuración.")
        return

    with open("config.json", "r") as f:
        config = json.load(f)

    # Capturar pantalla completa
    sct = scanner.sct.grab(scanner.monitor)
    img = cv2.cvtColor(np.array(sct), cv2.COLOR_BGRA2BGR)

    # Procesar Mano
    for i, roi in enumerate(config["my_hand"]):
        x, y, w, h = roi['x'], roi['y'], roi['w'], roi['h']
        crop = img[y:y+h, x:x+w]
        card = detector.detect_card(crop)
        
        color = (0, 255, 0) if card else (0, 0, 255)
        cv2.rectangle(img, (x, y), (x+w, y+h), color, 2)
        cv2.putText(img, f"MI MANO: {card if card else '?'}", (x, y-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

    # Procesar Board
    for i, roi in enumerate(config["board"]):
        x, y, w, h = roi['x'], roi['y'], roi['w'], roi['h']
        crop = img[y:y+h, x:x+w]
        card = detector.detect_card(crop)
        
        color = (255, 0, 0) if card else (0, 0, 255)
        cv2.rectangle(img, (x, y), (x+w, y+h), color, 2)
        cv2.putText(img, f"B{i}: {card if card else '?'}", (x, y-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

    cv2.imwrite("verification.png", img)
    print("Verificación guardada en 'verification.png'.")

if __name__ == "__main__":
    verify()

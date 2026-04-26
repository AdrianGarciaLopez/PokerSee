import cv2
import json
import os
from core.vision import ScreenScanner

def debug_calibration():
    if not os.path.exists("config.json"):
        print("Error: config.json no encontrado.")
        return

    with open("config.json", "r") as f:
        config = json.load(f)

    scanner = ScreenScanner()
    # Captura de pantalla completa
    sct = scanner.sct.grab(scanner.monitor)
    img = cv2.cvtColor(np.array(sct), cv2.COLOR_BGRA2BGR)

    # Dibujar ROI de la mano
    for roi in config["my_hand"]:
        x, y, w, h = roi['x'], roi['y'], roi['w'], roi['h']
        cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(img, "MANO", (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    # Dibujar ROI del board
    for i, roi in enumerate(config["board"]):
        x, y, w, h = roi['x'], roi['y'], roi['w'], roi['h']
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.putText(img, f"B{i}", (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

    # Dibujar ROI del pot
    roi = config["pot"]
    x, y, w, h = roi['x'], roi['y'], roi['w'], roi['h']
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 255), 2)

    cv2.imwrite("debug_calibration.png", img)
    print("Se ha generado 'debug_calibration.png'. Por favor, revísalo para ver si los cuadros coinciden con las cartas.")

if __name__ == "__main__":
    import numpy as np
    debug_calibration()

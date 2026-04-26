import cv2
import json
import os

def fix_templates():
    img = cv2.imread("debug_calibration.png")
    if img is None:
        print("No se encontró debug_calibration.png")
        return

    with open("config.json", "r") as f:
        config = json.load(f)

    out_dir = "assets/templates"
    if not os.path.exists(out_dir):
        os.makedirs(out_dir)

    # Nombres de las cartas que VEO en la imagen debug_calibration.png
    # B0: 6s, B1: Jc, B2: 8h
    # MANO 0: Tc, MANO 1: 5c
    
    # Extraer Board
    board_names = ["6s", "Jc", "8h"]
    for i, name in enumerate(board_names):
        roi = config["board"][i]
        x, y, w, h = roi['x'], roi['y'], roi['w'], roi['h']
        crop = img[y:y+h, x:x+w]
        cv2.imwrite(f"{out_dir}/{name}.png", crop)
        print(f"Template guardado: {name}")

    # Extraer Mano
    hand_names = ["Tc", "5c"]
    for i, name in enumerate(hand_names):
        roi = config["my_hand"][i]
        x, y, w, h = roi['x'], roi['y'], roi['w'], roi['h']
        crop = img[y:y+h, x:x+w]
        cv2.imwrite(f"{out_dir}/{name}.png", crop)
        print(f"Template guardado: {name}")

if __name__ == "__main__":
    fix_templates()

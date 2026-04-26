import cv2
import mss
import numpy as np
import json
import pyautogui

def interactive_calibration():
    print("--- Poker Oracle AI - Calibración Visual ---")
    print("Mueve el ratón sobre tus cartas. Verás una ventana con la previsualización.")
    print("Pulsa 'S' para GUARDAR la posición de la carta actual.")
    
    sct = mss.mss()
    config = {"my_hand": [], "board": [], "pot": None}
    
    steps = [
        ("CARTA MANO 1", "my_hand"),
        ("CARTA MANO 2", "my_hand"),
        ("BOARD 1", "board"),
        ("BOARD 2", "board"),
        ("BOARD 3", "board"),
        ("BOARD 4", "board"),
        ("BOARD 5", "board"),
        ("POT (Número del bote)", "pot"),
    ]

    for label, key in steps:
        print(f"\nConfigurando {label}...")
        while True:
            x, y = pyautogui.position()
            # Ajustar tamaño según si es carta o pot
            w, h = (100, 140) if key != "pot" else (120, 40)
            region = {'top': y-h//2, 'left': x-w//2, 'width': w, 'height': h}
            img = np.array(sct.grab(region))
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
            
            # Dibujar una guía
            cv2.rectangle(img, (0, 0), (w, h), (0, 255, 0), 2)
            cv2.putText(img, "PULSA 'S'", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            cv2.imshow("Calibrador - Previsualizacion", img)
            
            key_press = cv2.waitKey(1) & 0xFF
            if key_press == ord('s'):
                roi_data = {"x": x-w//2, "y": y-h//2, "w": w, "h": h}
                if key == "pot":
                    config[key] = roi_data
                else:
                    config[key].append(roi_data)
                print(f"[OK] {label} guardada.")
                break
            elif key_press == ord('q'):
                return

    cv2.destroyAllWindows()
    with open("config.json", "w") as f:
        json.dump(config, f, indent=4)
    print("\n[FIN] Calibración completada con éxito.")

if __name__ == "__main__":
    interactive_calibration()

import cv2
import os

def extract():
    img = cv2.imread("debug_calibration.png")
    if img is None: return

    output_dir = "assets/templates"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Coordenadas aproximadas basadas en la imagen debug para Monopoly Poker
    # Extraeremos Ranks y Suits conocidos
    
    # Ejemplo: En la imagen debug
    # B0 es un 6 de Picas. El 6 está arriba a la izquierda del cuadro.
    # Pero como los cuadros del usuario están centrados en el palo, 
    # ajustaremos para pillar el palo como primer template.
    
    crops = [
        {"name": "suit_spades", "rect": [510, 740, 40, 50]}, # B0 area
        {"name": "suit_clubs", "rect": [500, 860, 40, 50]},  # B1 area
        {"name": "suit_hearts", "rect": [500, 970, 40, 50]},  # B2 area
    ]

    for c in crops:
        y, x, h, w = c["rect"]
        roi = img[y:y+h, x:x+w]
        cv2.imwrite(f"{output_dir}/{c['name']}.png", roi)
        print(f"Template {c['name']} guardado.")

if __name__ == "__main__":
    extract()

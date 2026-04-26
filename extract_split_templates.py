import cv2
import os

def extract_ranks_suits():
    img = cv2.imread("debug_calibration.png")
    if img is None: return

    rank_dir = "assets/templates/ranks"
    suit_dir = "assets/templates/suits"
    for d in [rank_dir, suit_dir]:
        if not os.path.exists(d): os.makedirs(d)

    # Coordenadas relativas dentro del cuadro de 100x140
    # Basado en la imagen debug, vamos a extraer los trozos
    
    # 6s (B0) -> x=641, y=440
    # Rank "6" está aprox en [10:50, 10:45] dentro del cuadro
    # Suit "s" está aprox en [50:110, 20:80] dentro del cuadro
    
    crops = [
        {"type": "ranks", "name": "6", "roi": [450, 650, 40, 40]}, # Rank 6
        {"type": "ranks", "name": "J", "roi": [450, 785, 40, 40]}, # Rank J
        {"type": "ranks", "name": "8", "roi": [450, 910, 40, 40]}, # Rank 8
        {"type": "ranks", "name": "10", "roi": [700, 895, 40, 60]}, # Rank 10 (Mano 0)
        {"type": "ranks", "name": "5", "roi": [700, 1020, 40, 50]}, # Rank 5 (Mano 1)
        
        {"type": "suits", "name": "s", "roi": [510, 670, 40, 40]}, # Suit Spade
        {"type": "suits", "name": "c", "roi": [505, 800, 40, 40]}, # Suit Club
        {"type": "suits", "name": "h", "roi": [505, 930, 40, 40]}, # Suit Heart
    ]

    for c in crops:
        y, x, h, w = c["roi"]
        roi = img[y:y+h, x:x+w]
        cv2.imwrite(f"assets/templates/{c['type']}/{c['name']}.png", roi)
        print(f"Template {c['type']}/{c['name']} guardado.")

if __name__ == "__main__":
    extract_ranks_suits()

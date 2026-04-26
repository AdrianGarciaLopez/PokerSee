import cv2
import os

def extract_all_from_verification():
    img = cv2.imread("verification.png")
    if img is None: return

    rank_dir = "assets/templates/ranks"
    suit_dir = "assets/templates/suits"
    for d in [rank_dir, suit_dir]:
        if not os.path.exists(d): os.makedirs(d)

    # Coordenadas extraídas visualmente de verification.png
    # Ranks
    crops = [
        {"type": "ranks", "name": "9", "roi": [440, 345, 40, 45]},
        {"type": "ranks", "name": "K", "roi": [440, 410, 40, 45]},
        {"type": "ranks", "name": "A", "roi": [440, 545, 40, 45]},
        {"type": "ranks", "name": "3", "roi": [440, 615, 40, 45]},
        {"type": "ranks", "name": "4", "roi": [665, 485, 40, 45]},
        {"type": "ranks", "name": "7", "roi": [665, 540, 40, 45]},
        
        # Suits
        {"type": "suits", "name": "d", "roi": [490, 355, 45, 45]}, # Diamond
        {"type": "suits", "name": "s", "roi": [490, 420, 45, 45]}, # Spade
        {"type": "suits", "name": "h", "roi": [490, 485, 45, 45]}, # Heart
        {"type": "suits", "name": "c", "roi": [735, 500, 45, 45]}, # Club
    ]

    for c in crops:
        y, x, h, w = c["roi"]
        roi = img[y:y+h, x:x+w]
        # Convertir a gris para mejor matching
        roi_gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        cv2.imwrite(f"assets/templates/{c['type']}/{c['name']}.png", roi_gray)
        print(f"Extraído: {c['type']}/{c['name']}")

if __name__ == "__main__":
    extract_all_from_verification()

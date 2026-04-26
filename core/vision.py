import mss
import numpy as np
import cv2
import os

class ScreenScanner:
    def __init__(self):
        self.sct = mss.mss()
        self.monitor = self.sct.monitors[1]

    def capture_region(self, region):
        screenshot = self.sct.grab(region)
        img = np.array(screenshot)
        return cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

class CardDetector:
    def __init__(self, template_dir="assets/templates"):
        self.template_dir = template_dir
        self.ranks_templates = self._load_dir(os.path.join(template_dir, "ranks"))
        self.suits_templates = self._load_dir(os.path.join(template_dir, "suits"))

    def _load_dir(self, path):
        templates = {}
        if not os.path.exists(path): return templates
        for f in os.listdir(path):
            if f.endswith(".png"):
                name = f.replace(".png", "")
                templates[name] = cv2.imread(os.path.join(path, f), 0)
        return templates

    def detect_card(self, card_img):
        """
        Detecta carta separando Rank y Suit con recortes precisos.
        """
        # Monopoly Poker: Rank está en el cuarto superior izquierdo
        # Suit está en la mitad inferior derecha
        h, w = card_img.shape[:2]
        rank_roi = card_img[0:int(h*0.5), 0:int(w*0.5)]
        suit_roi = card_img[int(h*0.4):h, int(w*0.3):w]
        
        # Procesar Rank
        rank_gray = cv2.cvtColor(rank_roi, cv2.COLOR_BGR2GRAY)
        _, rank_thresh = cv2.threshold(rank_gray, 150, 255, cv2.THRESH_BINARY_INV)
        best_rank = self._match(rank_thresh, self.ranks_templates, threshold=0.6)
        
        # Procesar Suit
        is_red = self.get_suit_by_color(suit_roi) == "red"
        suit_gray = cv2.cvtColor(suit_roi, cv2.COLOR_BGR2GRAY)
        _, suit_thresh = cv2.threshold(suit_gray, 150, 255, cv2.THRESH_BINARY_INV)
        
        valid_suits = {k: v for k, v in self.suits_templates.items() if (k in "hd") == is_red}
        best_suit = self._match(suit_thresh, valid_suits, threshold=0.6)
        
        if best_rank and best_suit:
            rank_map = {"10": "T"}
            r = rank_map.get(best_rank, best_rank)
            return f"{r}{best_suit}"
        
        return None

    def _match(self, img_thresh, templates, threshold=0.8):
        best_name = None
        max_val = -1
        h_img, w_img = img_thresh.shape[:2]
        
        for name, template in templates.items():
            # Asegurar que la plantilla también esté en binario
            _, temp_thresh = cv2.threshold(template, 150, 255, cv2.THRESH_BINARY_INV)
            h_temp, w_temp = temp_thresh.shape[:2]
            
            # Si la plantilla es más grande que la zona de búsqueda, redimensionarla
            if h_temp > h_img or w_temp > w_img:
                temp_thresh = cv2.resize(temp_thresh, (min(w_img, w_temp), min(h_img, h_temp)))
            
            res = cv2.matchTemplate(img_thresh, temp_thresh, cv2.TM_CCOEFF_NORMED)
            _, val, _, _ = cv2.minMaxLoc(res)
            if val > max_val:
                max_val = val
                best_name = name
        
        return best_name if max_val > threshold else None

    def get_suit_by_color(self, img):
        """
        Detecta si el palo es rojo (h/d) o negro (s/c).
        """
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        # Rango para el Rojo (pueden ser dos rangos en HSV)
        lower_red1 = np.array([0, 70, 50])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([170, 70, 50])
        upper_red2 = np.array([180, 255, 255])
        
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        red_mask = cv2.add(mask1, mask2)
        
        if np.sum(red_mask) > 100: # Si hay suficientes píxeles rojos
            return "red"
        return "black"

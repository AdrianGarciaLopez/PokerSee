import time
import json
import os
import cv2
import numpy as np
import traceback
from core.vision import ScreenScanner, CardDetector
from core.engine import PokerEngine
from ui.overlay import PokerOverlay

class PokerOracle:
    def __init__(self):
        self.scanner = ScreenScanner()
        self.detector = CardDetector()
        self.engine = PokerEngine()
        self.overlay = PokerOverlay()
        self.config = self._load_config()
        self.debug_count = 0

    def _load_config(self):
        if os.path.exists("config.json"):
            with open("config.json", "r") as f:
                return json.load(f)
        return None

    def process_pot(self):
        if not self.config or "pot" not in self.config or self.config["pot"] is None: 
            return 0
        roi = self.config["pot"]
        img = self.scanner.capture_region({'top': roi['y'], 'left': roi['x'], 'width': roi['w'], 'height': roi['h']})
        # Lógica de OCR para el Pot (Simplificada)
        # Por ahora devolvemos un valor base o 0
        return 1000 

    def process_cards(self):
        if not self.config: return [], []
        
        my_hand = []
        for roi in self.config["my_hand"]:
            img = self.scanner.capture_region({'top': roi['y'], 'left': roi['x'], 'width': roi['w'], 'height': roi['h']})
            card = self.detector.detect_card(img)
            if card: my_hand.append(card)
            else:
                # Guardar para entrenamiento si no se reconoce
                if self.debug_count < 10:
                    cv2.imwrite(f"assets/unknown_card_{self.debug_count}.png", img)
                    self.debug_count += 1

        board = []
        for roi in self.config["board"]:
            img = self.scanner.capture_region({'top': roi['y'], 'left': roi['x'], 'width': roi['w'], 'height': roi['h']})
            card = self.detector.detect_card(img)
            if card: board.append(card)
            
        return my_hand, board

    def run(self):
        print("Poker Oracle AI - Iniciando ciclo de análisis...")
        
        while True:
            try:
                if self.config:
                    hand, board = self.process_cards()
                    pot = self.process_pot()
                    
                    if len(hand) == 2:
                        equity = self.engine.calculate_equity(hand, board)
                        action = self.engine.suggest_action(equity)
                        status = f"{' '.join(hand)} | {' '.join(board)}"
                    else:
                        equity = 0
                        action = "ESPERANDO CARTAS"
                        status = f"Detectadas: {len(hand)} cartas"

                    self.overlay.update_info(status, equity, action)
                else:
                    self.overlay.update_info("No calibrado", 0, "Ejecuta calibrate.py")
                
                time.sleep(1)
                self.overlay.root.update()
            except Exception as e:
                print(f"Error en el bucle:")
                traceback.print_exc()
                time.sleep(2)

if __name__ == "__main__":
    oracle = PokerOracle()
    oracle.run()

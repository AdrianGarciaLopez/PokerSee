# PokerWatch 🃏👁️

**PokerWatch** es un asistente de poker en tiempo real diseñado para juegos como Monopoly Poker. Utiliza visión por computadora avanzada y un motor de probabilidad GTO para sugerir la mejor jugada basándose en las cartas detectadas en pantalla.

## 🚀 Características
- **Detección Visual Dinámica:** Reconoce rangos (números) y palos por separado mediante Template Matching.
- **Motor de Probabilidades:** Simulaciones de Monte Carlo para calcular el Equity contra manos aleatorias.
- **Overlay Flotante:** Interfaz semi-transparente que se superpone al juego con consejos en español.
- **Herramienta de Calibración:** Calibrador interactivo con vista previa para ajustar el área de escaneo.
- **Sistema de Auto-Aprendizaje:** Captura automáticamente cartas desconocidas para mejorar la base de datos.

## 🛠️ Instalación
1. Clona el repositorio.
2. Instala las dependencias:
   ```bash
   pip install mss opencv-python treys numpy pyautogui Pillow
   ```
3. Calibra tus cartas:
   ```bash
   python calibrate_pro.py
   ```
4. Inicia el asistente:
   ```bash
   python main.py
   ```

## ⚠️ Advertencia
Este software se ha creado con fines educativos. El uso de este tipo de herramientas en salas de poker online con dinero real suele estar prohibido y puede resultar en la suspensión de tu cuenta.

---
Desarrollado con ❤️ para amantes del Poker.

import tkinter as tk

class PokerOverlay:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Poker Oracle")
        self.root.attributes("-topmost", True)
        self.root.attributes("-alpha", 0.8) # Semi-transparente
        self.root.overrideredirect(True) # Quitar bordes de ventana
        
        # Posición inicial (puedes moverla)
        self.root.geometry("200x120+10+10")
        self.root.configure(bg="#1a1a1a")

        self.label_hand = tk.Label(self.root, text="Mano: --", fg="white", bg="#1a1a1a", font=("Arial", 10, "bold"))
        self.label_hand.pack(pady=5)

        self.label_equity = tk.Label(self.root, text="Equity: --%", fg="#00ff00", bg="#1a1a1a", font=("Arial", 12, "bold"))
        self.label_equity.pack(pady=5)

        self.label_action = tk.Label(self.root, text="ACCIÓN: ESPERANDO", fg="yellow", bg="#1a1a1a", font=("Arial", 10))
        self.label_action.pack(pady=5)

        self.heartbeat = tk.Label(self.root, text=".", fg="#333333", bg="#1a1a1a")
        self.heartbeat.place(x=185, y=5)
        self.hb_state = False

        # Hacer que se pueda arrastrar la ventana
        self.root.bind("<B1-Motion>", self._on_drag)
        self.root.bind("<Button-1>", self._on_click)

    def _on_click(self, event):
        self.x = event.x
        self.y = event.y

    def _on_drag(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

    def update_info(self, hand_str, equity, action):
        self.label_hand.config(text=f"Mano: {hand_str}")
        self.label_equity.config(text=f"Equity: {equity:.1%}")
        self.label_action.config(text=f"ACCION: {action}")
        
        # Blinking heartbeat
        self.hb_state = not self.hb_state
        self.heartbeat.config(fg="#00ff00" if self.hb_state else "#333333")
        
        self.root.update()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    overlay = PokerOverlay()
    overlay.update_info("As Ks", 0.65, "RAISE")
    overlay.run()

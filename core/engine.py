from treys import Card, Evaluator
import random

class PokerEngine:
    def __init__(self):
        self.evaluator = Evaluator()

    def str_to_card(self, card_str):
        """Convierte 'Ah' a formato Treys"""
        return Card.new(card_str)

    def calculate_hand_strength(self, hole_cards, board):
        """
        Calcula el score de la mano (menor es mejor en Treys)
        hole_cards: list of str, e.g. ['As', 'Kd']
        board: list of str, e.g. ['Tc', 'Jh', '2d']
        """
        hand = [self.str_to_card(c) for c in hole_cards]
        community = [self.str_to_card(c) for c in board]
        return self.evaluator.evaluate(hand, community)

    def get_hand_class(self, hole_cards, board):
        score = self.calculate_hand_strength(hole_cards, board)
        return self.evaluator.class_to_string(self.evaluator.get_rank_class(score))

    def calculate_equity(self, hole_cards, board, n_iterations=1000):
        """
        Calcula el equity aproximado mediante simulación de Monte Carlo
        """
        # Eliminar duplicados y validar
        unique_cards = list(set(hole_cards + board))
        if len(unique_cards) != len(hole_cards) + len(board):
            return 0.5 # Si hay duplicados (error de detección), devolvemos 50/50 o 0
            
        try:
            hand = [self.str_to_card(c) for c in hole_cards]
            community = [self.str_to_card(c) for c in board]
            
            wins = 0
            for _ in range(n_iterations):
                deck = self._get_full_deck_minus(hand + community)
                
                # Completar board si falta
                needed_board = 5 - len(community)
                sim_board = community + random.sample(deck, needed_board)
                
                # Cartas del oponente
                remaining_deck = [c for c in deck if c not in sim_board]
                opp_hand = random.sample(remaining_deck, 2)
                
                our_score = self.evaluator.evaluate(hand, sim_board)
                opp_score = self.evaluator.evaluate(opp_hand, sim_board)
                
                if our_score < opp_score: # Menor score es mejor
                    wins += 1
                elif our_score == opp_score:
                    wins += 0.5
                    
            return wins / n_iterations
        except Exception as e:
            print(f"Error en calculo de equity: {e}")
            return 0

    def _get_full_deck_minus(self, excluded_cards):
        full_deck = []
        for r in '23456789TJQKA':
            for s in 'hsdc':
                card = Card.new(r+s)
                if card not in excluded_cards:
                    full_deck.append(card)
        return full_deck

    def suggest_action(self, equity, pot_odds=0.5):
        """
        Lógica simple basada en Equity vs Pot Odds
        """
        if equity > pot_odds + 0.15:
            return "SUBIR (RAISE)"
        elif equity > pot_odds:
            return "IGUALAR / PASAR (CALL/CHECK)"
        else:
            return "RETIRARSE (FOLD)"

if __name__ == "__main__":
    engine = PokerEngine()
    my_hand = ['Ah', 'As']
    board = ['2d', '7h', 'Tc']
    equity = engine.calculate_equity(my_hand, board)
    print(f"Equity de {my_hand} en {board}: {equity:.2%}")
    print(f"Sugerencia: {engine.suggest_action(equity)}")

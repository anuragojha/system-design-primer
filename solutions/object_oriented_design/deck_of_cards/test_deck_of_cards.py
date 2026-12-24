import json
from pathlib import Path
import sys
import unittest

_REPO_ROOT = str(Path(__file__).resolve().parents[3])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from solutions.object_oriented_design.deck_of_cards.deck_of_cards import (  # noqa: E402
    BlackJackCard,
    BlackJackHand,
    Deck,
    Hand,
    Suit,
)


class DeckOfCardsTest(unittest.TestCase):

    def test_card_validation_and_face_values(self):
        with self.assertRaises(TypeError):
            BlackJackCard(True, Suit.SPADE)
        with self.assertRaises(TypeError):
            BlackJackCard(10.5, Suit.HEART)
        with self.assertRaises(ValueError):
            BlackJackCard(0, Suit.CLUBS)
        with self.assertRaises(ValueError):
            BlackJackCard(14, Suit.DIAMOND)

        ace = BlackJackCard(1, Suit.SPADE)
        ten = BlackJackCard(10, Suit.HEART)
        jack = BlackJackCard(11, Suit.CLUBS)
        king = BlackJackCard(13, Suit.DIAMOND)
        self.assertTrue(ace.is_ace())
        self.assertFalse(ace.is_face_card())
        self.assertEqual(ace.value, 1)
        self.assertFalse(ten.is_face_card())
        self.assertEqual(ten.value, 10)
        self.assertTrue(jack.is_face_card())
        self.assertEqual(jack.value, 10)
        self.assertTrue(king.is_face_card())
        self.assertEqual(king.value, 10)

    def test_blackjack_hand_scoring_with_soft_and_hard_aces(self):
        self.assertEqual(BlackJackHand().score(), 0)
        self.assertEqual(BlackJackHand([]).possible_scores(), [0])

        blackjack = BlackJackHand([
            BlackJackCard(1, Suit.SPADE),
            BlackJackCard(13, Suit.HEART),
        ])
        self.assertEqual(blackjack.score(), 21)

        two_aces_and_nine = BlackJackHand([
            BlackJackCard(1, Suit.SPADE),
            BlackJackCard(1, Suit.HEART),
            BlackJackCard(9, Suit.CLUBS),
        ])
        self.assertEqual(two_aces_and_nine.possible_scores(), [11, 21, 31])
        self.assertEqual(two_aces_and_nine.score(), 21)

        four_aces = BlackJackHand([BlackJackCard(1, s) for s in Suit])
        self.assertEqual(four_aces.score(), 14)

        busted_with_ace = BlackJackHand([
            BlackJackCard(1, Suit.SPADE),
            BlackJackCard(13, Suit.HEART),
            BlackJackCard(8, Suit.CLUBS),
            BlackJackCard(5, Suit.DIAMOND),
        ])
        self.assertEqual(busted_with_ace.score(), 24)

    def test_defensive_copy_and_deck_deal_and_shuffle(self):
        source_cards = [BlackJackCard(2, Suit.HEART), BlackJackCard(3, Suit.SPADE)]
        hand = Hand(source_cards)
        deck = Deck(source_cards)
        source_cards.clear()
        self.assertEqual(len(hand.cards), 2)
        self.assertEqual(deck.remaining_cards(), 2)

        self.assertIsNone(Deck().deal_card())

        full_deck = Deck([
            BlackJackCard(v, s) for s in Suit for v in range(1, 14)
        ])
        self.assertEqual(full_deck.remaining_cards(), 52)
        first = full_deck.deal_card()
        second = full_deck.deal_card()
        self.assertFalse(first.is_available)
        self.assertFalse(second.is_available)
        self.assertEqual(full_deck.remaining_cards(), 50)

        full_deck.shuffle()
        self.assertEqual(full_deck.remaining_cards(), 52)
        self.assertEqual(full_deck.deal_index, 0)
        self.assertTrue(all(c.is_available for c in full_deck.cards))

        # Exhaust entire deck.
        dealt = [full_deck.deal_card() for _ in range(52)]
        self.assertEqual(len(dealt), 52)
        self.assertEqual(full_deck.remaining_cards(), 0)
        self.assertIsNone(full_deck.deal_card())

    def test_notebook_parity_and_formatting(self):
        here = Path(__file__).resolve().parent
        py_text = (here / 'deck_of_cards.py').read_text(encoding='utf-8')
        nb_raw = (here / 'deck_of_cards.ipynb').read_text(encoding='utf-8')
        self.assertTrue(py_text.endswith('\n') and not py_text.endswith('\n\n'))
        self.assertTrue(nb_raw.endswith('\n') and not nb_raw.endswith('\n\n'))

        nb = json.loads(nb_raw)
        code_cell = nb['cells'][4]
        self.assertIsNone(code_cell['execution_count'])
        self.assertEqual(code_cell['outputs'], [])
        self.assertEqual(code_cell['source'][0], '%%writefile deck_of_cards.py\n')
        cell_body = ''.join(code_cell['source'][1:]) + '\n'
        self.assertEqual(cell_body, py_text)
        compile(cell_body, 'deck_of_cards.ipynb', 'exec')


if __name__ == '__main__':
    unittest.main()

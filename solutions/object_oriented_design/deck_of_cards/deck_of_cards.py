from abc import ABCMeta, abstractmethod
from enum import Enum
import random
import sys


class Suit(Enum):

    HEART = 0
    DIAMOND = 1
    CLUBS = 2
    SPADE = 3


class Card(metaclass=ABCMeta):

    def __init__(self, value, suit):
        self.value = value
        self.suit = suit
        self.is_available = True

    @property
    @abstractmethod
    def value(self):
        pass

    @value.setter
    @abstractmethod
    def value(self, other):
        pass


class BlackJackCard(Card):

    def __init__(self, value, suit):
        super(BlackJackCard, self).__init__(value, suit)

    def is_ace(self):
        return self._value == 1

    def is_face_card(self):
        """Jack = 11, Queen = 12, King = 13"""
        return 10 < self._value <= 13

    @property
    def value(self):
        if self.is_ace():
            return 1
        elif self.is_face_card():
            return 10
        else:
            return self._value

    @value.setter
    def value(self, new_value):
        if isinstance(new_value, bool) or not isinstance(new_value, int):
            raise TypeError('Card value must be an integer: {!r}'.format(new_value))
        if 1 <= new_value <= 13:
            self._value = new_value
        else:
            raise ValueError('Invalid card value: {}'.format(new_value))


class Hand(object):

    def __init__(self, cards=None):
        self.cards = list(cards) if cards is not None else []

    def add_card(self, card):
        self.cards.append(card)

    def score(self):
        total_value = 0
        for card in self.cards:
            total_value += card.value
        return total_value


class BlackJackHand(Hand):

    BLACKJACK = 21

    def __init__(self, cards=None):
        super(BlackJackHand, self).__init__(cards)

    def score(self):
        min_over = sys.maxsize
        max_under = -sys.maxsize
        for score in self.possible_scores():
            if self.BLACKJACK < score < min_over:
                min_over = score
            elif max_under < score <= self.BLACKJACK:
                max_under = score
        return max_under if max_under != -sys.maxsize else min_over

    def possible_scores(self):
        """Return a list of possible scores, taking Aces into account."""
        total = 0
        num_aces = 0
        for card in self.cards:
            total += card.value
            if card.is_ace():
                num_aces += 1
        return [total + 10 * k for k in range(num_aces + 1)]


class Deck(object):

    def __init__(self, cards=None):
        self.cards = list(cards) if cards is not None else []
        self.deal_index = 0

    def remaining_cards(self):
        return max(0, len(self.cards) - self.deal_index)

    def deal_card(self):
        if self.deal_index < 0 or self.deal_index >= len(self.cards):
            return None
        card = self.cards[self.deal_index]
        card.is_available = False
        self.deal_index += 1
        return card

    def shuffle(self):
        random.shuffle(self.cards)
        self.deal_index = 0
        for card in self.cards:
            card.is_available = True

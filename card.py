import random


class CardGen:
    attributes = None
    converter_rank = { 1 : 'Ace', 2 : '2', 3 : '3', 4 : '4', 5 : '5', 6 : '6', 7 : '7', 8 : '8', 9 : '9', 10 : '10', 11 : 'Jack', 12 : 'Queen', 13 : 'King'}
    converter_suit = { 1 : 'Spades', 2 : 'Hearts', 3 : 'Clubs', 4 : 'Diamonds'}

    border_check1: list[str] = [2, 3, 4, 5, 6, 7, 8, 9, 10]
    border_check2: list[str] = [11, 12, 13, 1]
    border_check3: list[str] = ['blank']
    border_maker: dict[str, str] = {
        "1_left": "[",
        "1_right": "]",
        "2_left": "(",
        "2_right": ")",
        "3_left": "{",
        "3_right": "}"
    }

    def __init__(self, rank:int, suit:int):
        self.rank = rank
        self.suit = suit
        self.card_name = self.converter_rank.get(rank) + " of " + self.converter_suit.get(suit)

        if rank in self.border_check1:
            self.border_value: int = 1

        elif rank in self.border_check2:
            self.border_value: int = 2

        elif rank in self.border_check3:
            self.border_value: int = 3

        else:
            self.border_value: int = 0

    @property
    def border(self):
        self.bordered_card = self.border_maker[f"{self.border_value}_left"] + self.card_name + self.border_maker[f"{self.border_value}_right"]
        #for debugging purposes, don't listen to warning

        return self.bordered_card
    
    def __repr__(self):
        return self.card_name




class Deck:
#instead of always having to refer to self.deck you can go use return_result to instantly get that

    rank_deck: int = 0
    suit_deck: int = 0
    rank_list_deck: list[str] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    suit_list_deck: list[str] = [1, 2, 3, 4]

    def __init__(self, deck_52 = False):


        self.deck: list = []

        if deck_52:
            for suit in self.suit_list_deck:
                for rank in self.rank_list_deck:
                    self.deck.append(CardGen(rank, suit))

        self.copy_deck: list = self.deck.copy()


    def add_card(self, card_to_add: CardGen, return_result: bool = False):

        if card_to_add.rank not in self.rank_list_deck or card_to_add.suit not in self.suit_list_deck:
            raise Exception("Card not real")

        if isinstance(card_to_add, CardGen) == False:
            raise Exception("Not built with CardGen class")
        
        self.deck.append(card_to_add)
        self.copy_deck.append(card_to_add)
        #blueprint for adding card: Deck.add_card(CardGen(Rank_num, Suit_num))

        if return_result == True:
            return self.deck


    def make_hand(self, amount: int, return_result: bool = False):
        self.hand: list = []

        for _ in range(amount):
            self.hand.append(self.deck.pop(random.randint(0, len(self.deck) - 1)))

        if return_result == True:
            return self.hand

        #do I want to just return this or make as class variable? Class variable better because then I can make methods for it, but then do I make a new class for hand instead?? Just do class rn. I did sep class but in a completely different meaning yay
    
    def reset_deck(self, return_result: bool = False):
        self.deck = self.copy_deck.copy()

        self.hand: list = []

        if return_result == True:
            return self.deck

    def __str__(self):
        return ", ".join([card.card_name for card in self.deck])


if __name__ == "__main__":
    #print(deck := Deck().deck_52(return_result= True))
    #print(deck)

    deck2 = Deck(True)
    deck2.add_card(CardGen(rank= 11, suit= 2))
    print([card.border for card in deck2.deck])

    #print([card for card in deck.deck])

    #print(tuple(card for card in deck))

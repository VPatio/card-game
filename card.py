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
        self.simple = (rank, suit)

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

        return self.bordered_card
    
    def __repr__(self):
        return self.card_name


class Deck:

    plays = {
        "High Card" : [( (0, 0) ), [15, 1], "Sorry"],
        "Pair" : [( (0, 0),  (0, 0) ), [15, 2], "Multiple"],
        "Triple" : [( (0, 0), (0, 0), (0, 0) ), [15, 3], "Multiple"],
        "Mini Straight" : [( (0, 0), (1, 0), (2, 0) ), [35, 2], "Sequential"],
        "Impossible" : [( (0, 0), (0, 0), (0, 0), (0, 0), (0, 0) ), [50, 4], "Multiple"],
        "Flush" : [( (0, 0), (0, 0), (0, 0), (0, 0), (0, 0) ), [50, 5], "Suit"],
        "Mini Flush" : [( (0, 0), (0, 0), (0, 0)), [25, 2], "Suit"]
    }

    rank_deck: int = 0
    suit_deck: int = 0
    rank_list_deck: list[str] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
    suit_list_deck: list[str] = [1, 2, 3, 4]

    def __init__(self, *cards, deck_52 = False):

        self.deck: list = []

        if deck_52:
            for suit in self.suit_list_deck:
                for rank in self.rank_list_deck:
                    self.add_card(CardGen(rank, suit))

        if cards:
            for rank, suit in cards:
                self.add_card(CardGen(rank, suit))

        self.copy_deck: list = self.deck.copy()


    def add_card(self, card_to_add: CardGen, return_result: bool = False):

        if card_to_add.rank not in self.rank_list_deck or card_to_add.suit not in self.suit_list_deck:
            raise Exception("Card not real")

        if isinstance(card_to_add, CardGen) == False:
            raise Exception("Not built with CardGen class")
        
        self.deck.append(card_to_add)
        self.copy_deck = self.deck.copy()
        #blueprint for adding card: Deck.add_card(CardGen(Rank_num, Suit_num))

        if return_result == True:
            return self.deck


    def make_hand(self, amount: int, return_result: bool = False):
        self.hand: list = []

        for _ in range(amount):
            self.hand.append(self.deck.pop(random.randint(0, len(self.deck) - 1)))

        if return_result == True:
            return tuple([card.simple for card in self.hand])

        #do I want to just return this or make as class variable? Class variable better because then I can make methods for it, but then do I make a new class for hand instead?? Just do class rn. I did sep class but in a completely different meaning yay
    
    def reset_deck(self, return_result: bool = False):
        self.deck = self.copy_deck.copy()

        self.hand: list = []

        if return_result == True:
            return self.deck

    def play(self, play_name):

        if play_name == "High Card":
            return True

        play_copy = Deck.plays[play_name][0]
        play_type = Deck.plays[play_name][2]

        temp_simple_ranks = []
        temp_simple_suits = []
        for stuff_card in self.deck:
            temp_simple_ranks.append(stuff_card.rank)
            temp_simple_suits.append(stuff_card.suit)
        adder = 1

        if play_type in ("Multiple", "Sequential"):

            while True:
                breaker = False

                for counter, play_set in enumerate(play_copy):

                    if breaker == True:
                        break

                    while True:
                        if adder + play_set[0] in temp_simple_ranks:

                            temp_simple_ranks.remove(adder + play_set[0])

                            if counter == len(play_copy) - 1:
                                return True
                            
                            break
                        else:
                            adder += 1

                            if adder > 13:
                                return False
                            
                            breaker = True
                            break

        if play_type == "Suit":
        
            while True:
                breaker = False

                for counter, play_set in enumerate(play_copy):
        
                    if breaker == True:
                        break
        
                    while True:
                        if adder + play_set[1] in temp_simple_suits:
        
                            temp_simple_suits.remove(adder + play_set[1])
        
                            if counter == len(play_copy) - 1:
                                return True
                                    
                            break
                        else:
                            adder += 1
        
                            if adder > 4:
                                return False
                                    
                            breaker = True
                            break

    @property
    def simple_deck(self):
        return [ (card.rank, card.suit) for card in self.deck]

    def __str__(self):
        return ", ".join([card.card_name for card in self.deck])


if __name__ == "__main__":
    #print(deck := Deck().deck_52(return_result= True))
    #print(deck)

    deck2 = Deck((1,1))
    deck2.add_card(CardGen(rank= 11, suit= 2))
    print([card.simple for card in deck2.deck])

    #print([card for card in deck.deck])

    #print(tuple(card for card in deck))

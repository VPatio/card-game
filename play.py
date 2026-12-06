#remember the really cool tech of how you can use local variables in a class method so that its for the cool shi but isnt attribute
import card

class SimplifiedCard:

    plays_possible = []

    def __init__(self, cards: card.CardGen): #cards needs to be plural; multiple items
        self.simple_cards = []

        for card in cards:
            self.simple_cards.append((card.rank, card.suit))

        self.simple_cards_arranged_by_rank = list(sorted(self.simple_cards, key = lambda x: x[0]))
        self.simple_ranks = [rank for rank, suit in self.simple_cards]
        self.simple_suits = [suit for rank, suit in self.simple_cards]

        self.plays = {
            "High Card" : [( (0, 0) ), [15, 1], "Sorry"],
            "Pair" : [( (0, 0),  (0, 0) ), [15, 2], "Multiple"],
            "Triple" : [( (0, 0), (0, 0), (0, 0) ), [15, 3], "Multiple"],
            "Mini Straight" : [( (0, 0), (1, 0), (2, 0) ), [35, 2], "Sequential"],
            "Impossible" : [( (0, 0), (0, 0), (0, 0), (0, 0), (0, 0) ), [50, 4], "Multiple"],
            "Flush" : [( (0, 0), (0, 0), (0, 0), (0, 0), (0, 0) ), [50, 5], "Suit"],
            "Mini Flush" : [( (0, 0), (0, 0), (0, 0)), [25, 2], "Suit"]
            }


    
    def play(self, play_name):

        play_copy = self.plays[play_name][0]
        temp_simple_ranks = self.simple_ranks.copy()
        temp_simple_suits = self.simple_suits.copy()
        adder = 1
        print(self.simple_suits) if self.plays[play_name][2] == "Suit" else print(self.simple_ranks)

        if play_name == "High Card":
            return True
        
        if self.plays[play_name][2] in ("Multiple", "Sequential"):

            while True:
                print("RESET")
                breaker = False

                for counter, play_set in enumerate(play_copy):

                    if breaker == True:
                        break

                    print(f"ITERATION: {1 + ( len(self.simple_ranks) - len(temp_simple_ranks))}")

                    while True:

                        if adder + play_set[0] in temp_simple_ranks:
                            print(f"card: [rank: {(adder + play_set[0])}] [no suit]")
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
                

        if self.plays[play_name][2] == "Suit":

            while True:
                breaker = False

                for counter, play_set in enumerate(play_copy):
                    print(f"ITERATION: {1 + ( len(self.simple_suits) - len(temp_simple_suits))}")

                    if breaker == True:
                        break

                    while True:

                        if adder + play_set[1] in temp_simple_suits:
                            print(f"card: [no rank] [suit: {(adder + play_set[1])}]")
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
                


    def __str__(self):
        return str(self.simple_cards)


if __name__ == "__main__":

    hand = card.Deck.make_hand(card.Deck(), 10, return_result = True)


    simplified_hand = SimplifiedCard(hand)
    print(simplified_hand)
    print(simplified_hand.play("Mini Straight"))
    #print(simplified_hand.play_copy)
    #print(simplified_hand.simple_cards)
    #print(simplified_hand.adder)
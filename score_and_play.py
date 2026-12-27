import card

plays = {
    "High Card" : [( (1, 1) ), [15, 1], "Sorry"],
    "Pair" : [( (1, 1),  (1, 1) ), [15, 2], "Multiple"],
    "Triple" : [( (1, 1), (1, 1), (1, 1) ), [15, 3], "Multiple"],
    "Mini Straight" : [( (1, 1), (2, 1), (3, 1) ), [35, 2], "Sequential"],
    "Impossible" : [( (1, 1), (1, 1), (1, 1), (1, 1), (1, 1) ) , [50, 4], "Multiple"],
    "Flush" : [( (1, 1), (1, 1), (1, 1), (1, 1), (1, 1) ), [50, 5], "Suit"],
    "Mini Flush" : [( (1, 1), (1, 1), (1, 1) ), [25, 2], "Suit"] 
    }

def check_play(your_cards):
    while True:
        if all(card.rank > 1 for card in your_cards.deck):
            
            your_cards_copy = your_cards.deck
            your_cards = card.Deck(deck_52 = False)

            for your_card in your_cards_copy:
                your_cards.add_card( card.CardGen(your_card.rank - 1, your_card.suit) )

        elif all(card.suit > 1 for card in your_cards.deck):

            your_cards_copy = your_cards.deck
            your_cards = card.Deck(deck_52 = False)

            for your_card in your_cards_copy:
                your_cards.add_card( card.CardGen(your_card.rank, your_card.suit - 1) )

        else:
            break

    your_cards_tuple = tuple( your_card.simple for your_card in your_cards.deck)

    for key in reversed(plays):
        if your_cards_tuple == plays[key][0]:
            return key
    return False

my_cards = card.Deck( *([(1,1)] * 5), deck_52 = False)
print([my_card.simple for my_card in my_cards.deck])

print(check_play(my_cards))
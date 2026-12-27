import card


deck = card.Deck((1,1), (1,1), deck_52= True)
hand = card.Deck(*deck.make_hand(10, True))

print(hand.play("Mini Straight"))
print(f" hand: {[card_.simple for card_ in hand.deck]} \n\n")
print(f" deck: {[card_.simple for card_ in deck.deck]} \n\n")
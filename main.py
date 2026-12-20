import card

hand = card.Deck(True)
hand.make_hand(10)

print(hand.play("Mini Straight"))
print(hand.hand)
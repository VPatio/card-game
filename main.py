import card
import play

hand = play.SimplifiedCard(card.Deck.make_hand(card.Deck(True), 10, True))

print(f"You can play a Mini Straight, \nThis was your hand: {[cardo.card_name for cardo in hand]}") if hand.play("Mini Straight") else print(hand)
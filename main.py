from tkinter import *
import random
from PIL import ImageTk, Image

root = Tk()
root.title("War Card Game")
root.geometry('500x700')
root.configure(bg='green')





deck = []
p1_hand = []
p2_hand = []
table_cards = [] 

for i in range(52):
    img = ImageTk.PhotoImage(Image.open(f"card{i+1}.png").resize((70, 100)))
    deck.append({"image": img, "rank": i // 4})


def start_game():
    global p1_hand, p2_hand
    random.shuffle(deck)
    p1_hand = deck[0:26]
    p2_hand = deck[26:52]
    update_counts()

def update_counts():
    p1_label.config(text=f"P1 Cards: {len(p1_hand)}")
    p2_label.config(text=f"P2 Cards: {len(p2_hand)}")

def count_high_cards(hand):
    high_card_count = 0
    for card in hand:
        if card["rank"] > 10: 
            high_card_count += 1
    return high_card_count
def play_round():
    global p1_hand, p2_hand, table_cards
    if len(p1_hand) == 0:
        result_label.config(text="PLAYER 2 WINS THE GAME!", fg="orange")
        return
    if len(p2_hand) == 0:
        result_label.config(text="PLAYER 1 WINS THE GAME!", fg="orange")
        return
    c1 = p1_hand.pop(0)
    c2 = p2_hand.pop(0)
    p1_card.config(image=c1["image"])
    p2_card.config(image=c2["image"])
    table_cards.extend([c1, c2])

    if c1["rank"] > c2["rank"]:
        random.shuffle(table_cards)
        p1_hand.extend(table_cards)
        table_cards = []
        result_label.config(text="Player 1 Wins Round", fg="yellow")
    elif c2["rank"] > c1["rank"]:
        random.shuffle(table_cards)
        p2_hand.extend(table_cards)
        table_cards = []
        result_label.config(text="Player 2 Wins Round", fg="yellow") 
    else:
        result_label.config(text="WAR! Burning 1 card each", fg="red")
        if len(p1_hand) > 1 and len(p2_hand) > 1:
            table_cards.append(p1_hand.pop(0))
            table_cards.append(p2_hand.pop(0))
    update_counts()

p1_label = Label(root, text="", bg="green", fg="white", font=("Arial", 12))
p1_label.pack(pady=10)
p1_card = Label(root, bg="green")
p1_card.place(x=215, y=100)
result_label = Label(root, text="Press 'Play' to Start", bg="green", fg="yellow", font=("Arial", 12, "bold"), wraplength=150)
result_label.place(x=175, y=250, width=150)
p2_card = Label(root, bg="green")
p2_card.place(x=215, y=350)
p2_label = Label(root, text="", bg="green", fg="white", font=("Arial", 12))
p2_label.place(x=210, y=550)
btn_play = Button(root, text="PLAY NEXT CARD", command=play_round, bg="white", font=("Arial", 10, "bold"))
btn_play.place(x=180, y=300, width=140)

start_game()
root.mainloop()
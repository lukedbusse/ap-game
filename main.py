from tkinter import*
import random

root=Tk()
root.title=("War")
root.geometry('500x1000')
root.configure(bg='green')


    

def shuffle(deck, shuffled_deck):
    for card in range(len(deck)):
        rndnum = random.randint(1,len(deck))
        shuffled_deck.append(deck[rndnum-1])
        deck.pop(rndnum-1)
    return shuffled_deck
def play_card1(deck1, turn1):
    if turn1:
        card=deck1[0]
        deck1.pop(0)
    else:
        print("It's Player 2's turn.")
    turn1=False
    return turn1, deck1
def play_card1(deck2, turn2):
    if turn2:
        card=deck2[0]
        deck2.pop(0)
    else:
        print("It's Player 1's turn.")
    turn2=False
    return turn2, deck2



player1button = PhotoImage(file="C:\Users\S10061607\ap-game\card1.png")
player2button = PhotoImage(file="C:\Users\S10061607\ap-game\card2.png")

deck = []
for i in range(52):
    deck.append(ImageTk.PhotoImage(Image.open(f"card{i}.png")))
shuffled_deck = []
shuffle(deck, shuffled_deck)
deck1=shuffled_deck[0:25]
deck2=shuffled_deck[26:51]



p1deck = Button(root, image = player1button)
p1deck.place(x=200, y = 200, width = 70, height = 100)
p2deck = Button(root, image = player2button)
p2deck.place(x=200, y = 800, width = 70, height = 100)

root.mainloop()

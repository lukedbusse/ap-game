from tkinter import*
from PIL import Image, ImageTk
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



path="C:\Users\S10061607\Downloads\Code\card1.png"
player1button = Image.open(path)
path2="C:\Users\S10061607\Downloads\Code\card2.png"
player2button = Image.open(path2)

deck = ["H01","S01","C01","D01","H02","S02","C02","D02","H03","S03","C03","D03","H04","S04","C04","D04","H05","S05","C05","D05","H06","S06","C06","D06","H07","S07","C07","D07","H08","S08","C08","D08","H09","S09","C09","D09","H10","S10","C10","D10","H11","S11","C11","D11","H12","S12","C12","D12","H13","S13","C13","D13",]
shuffled_deck = []
shuffle(deck, shuffled_deck)
deck1=shuffled_deck[0:25]
deck2=shuffled_deck[26:51]

p1deck = Button(root, image = player1button)
p1deck.place(x=200, y = 200, width = 70, height = 100)
p2deck = Button(root, image = player2button)
p2deck.place(x=200, y = 800, width = 70, height = 100)

root.mainloop()

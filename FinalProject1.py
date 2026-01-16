from tkinter import *
from tkinter import messagebox
import random
FirstCard=None
SecondCard=None
Reveal=[]
Matched=[]
Moves=0
Click=True
PairsFound=0
def Skool():
    global FirstCard,SecondCard,Click,PairsFound
    if Moves>=20:
        messagebox.showinfo ("Game End","You reached the number of moves.\n You Lost! ☹")
        Bendboo.destroy ()
        return
    if Card_Value[FirstCard]==Card_Value[SecondCard]:
        Button1[FirstCard].config(background="Blue",foreground="Yellow",state=DISABLED)
        Button1[SecondCard].config(background="Blue",foreground="Yellow",state=DISABLED)
        Matched.extend([FirstCard,SecondCard])
        PairsFound+=1
        if PairsFound==8:
            messagebox.showinfo("You Win")
    else:
        Button1[FirstCard].config(text=("?"),background="Red",foreground="Yellow")
        Button1[SecondCard].config(text=("?"),background="Red",foreground="Yellow")
        Reveal.remove(FirstCard)
        Reveal.remove(SecondCard)
    FirstCard=None
    SecondCard=None
    Click=True
def Work(Index):
    global FirstCard,SecondCard,Moves,Click
    if not Click or Index in Reveal or Index in Matched:
        return
    Button1[Index].config(text=Card_Value[Index],foreground="Black",bg="Magenta")
    Reveal.append(Index)
    if FirstCard is None:
        FirstCard=Index
    else:
        SecondCard=Index
        Moves+=1
        Deloitte.config (text=(f"Moves:{Moves}"))
        Click=False
        Bendboo.after(1000,Skool)
Bendboo=Tk()
Bendboo.geometry("1125x580")
Bendboo.title ("Hopscotch")
Bendboo.config (bg="Maroon")
Tieker=Frame(Bendboo,bg="Cyan")
Tieker.pack (fill=X)
Cub=Label(Tieker,text="Pair Matching Game",font=("ALGERIAN",22),bg="Teal",foreground="Purple")
Cub.pack ()
Cacti=Frame(Bendboo,bg="Orange")
Cacti.pack (fill=X)
Deloitte=Label(Cacti,text="Moves: 0",font=("Bell MT",21),bg="Pink",foreground="Grey")
Deloitte.pack ()
OG=Frame(Bendboo,bg="Green")
OG.pack(pady=21)
Cards=["😨","🤗","🤐","😶","🤑","😚","😠","🤬"]
Card_Value=Cards*2
random.shuffle(Card_Value)
Button1=[]
Button_Index=0
for I in range(4):
    for J in range (4):
        Btn=Button(OG,text="?",font=("Ravie",22),background="Red",foreground="Yellow",width=9,height=1
                   ,command=lambda Idx=Button_Index:Work(Idx))
        Btn.grid(row=I,column=J,padx=4,pady=4)
        Button1.append(Btn)
        Button_Index+=1
Bendboo.mainloop ()
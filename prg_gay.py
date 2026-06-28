from customtkinter import *
import random
glist = [
    "I don't think so. Think a little harder.",
    "Think again.",
    "Dude, be honest with yourself.",
    "Think a bit more.",
    "😐😐😐😐 Are you sure????",
    "I don't think so.",
    "❌ Hint: You pressed the wrong button.",
    "Be honest with yourself.",
    "Hmmmm...",
    "Press the left one, bro.",
    "😐😐😐😐 Your effort is useless. This program can detect gays.",
    "😐😐😐😐 Dude, I'm a gay detector. You can't fool me.",
    "Stop fooling yourself.",
    "😑😑😑😑😑😑😑"
]
n=0
def as1 ():
    gl=random.choice(glist)
    label.configure(text=gl,font=("Bnazanin",18))
def as2 ():
    label.configure(text="😀✅ \n Ok SUCK MY DICK NOW !!! 😐👇 ", font=("Bnazanin",22),text_color="white")
    label.place(x=55,y=100)
    label2.destroy()
    btn1.destroy()
    btn2.destroy()
    btn4.destroy()
    return
def as3 ():
    global n
    as1()
    label.pack(pady=50)
    btn1.place(x=80 , y=150)
    btn2.place(x=300 , y=150)
    n+=1
    if n==20 :
        as5()
def as4():
    label.configure(text="Are you gay?", font=("Bnazanin", 25), text_color="white")
    btn1.place(x=80, y=150)
    btn2.place(x=300, y=150)
    btn3.destroy()

def as5():
    btn2.destroy()
    btn1.destroy()
    label.configure(text="Look man, you had too many wrong attempts, let me make your choice easier")
    btn4.pack(pady=30)
root=CTk()
sh=root.winfo_screenheight()
sw=root.winfo_screenwidth()
ph=(sh-150)//2
pw=(sw-250)//2
root.geometry(f"500x300+{pw}+{ph}")
root.title("why are you gay ?")
root.configure(fg_color="purple")
#root.resizable(False,False)
mfont=("Vazir",12)
label2 = CTkLabel(
    root,
    text=("P.S. If you quit the program or don't finish it, you're a fucking asshole (except me, of course).\nSo please answer the questions honestly."),
                        fg_color="red",text_color="white",font=mfont,corner_radius=5)
label2.pack(side="bottom",pady=15)
label=CTkLabel(root,text=" ",font=("Bnazanin",20),fg_color="purple")
label.pack(pady=50)
btn3=CTkButton(root,text="ENTER",font=("Bnazanin",25),fg_color="pink",corner_radius=15,hover_color="lightblue",width=100,height=30,command=as4,border_width=3,border_color="black",text_color="black")
btn3.pack(pady=10)
btn1=CTkButton(root,text="Yes I am Gay",font=("Bnazanin",20),fg_color="pink",command=as2,text_color="black",border_width=3,border_color="black",width=55,height=40,hover_color="green",corner_radius=90)
btn1.place(x=2940 , y=10)
btn2=CTkButton(root,text="No I'm not Gay",font=("Bnazanin",20),fg_color="pink",command=as3,text_color="black",border_width=3,border_color="black",width=55,height=40,hover_color="red",corner_radius=90)
btn2.place(x=5550 , y=10)
btn4=CTkButton(root,text="Tes I am Gay",font=("Bnazanin",25),fg_color="pink",text_color="black",command=as2,border_width=3,border_color="black",width=55,height=40,hover_color="green",corner_radius=300)
root.mainloop()

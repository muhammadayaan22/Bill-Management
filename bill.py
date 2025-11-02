from tkinter import *

root = Tk()
root.geometry("1000x580")
root.title("Cash Counter")
root.resizable(False,False)

def Reset():
    entry_chck_bir.delete(0,END)
    entry_chck_pul.delete(0, END)
    entry_bf_bir.delete(0,END)
    entry_bf_pul.delete(0,END)
    entry_chck_kar.delete(0,END)
    entry_roti.delete(0,END)
    entry_raita.delete(0,END)
    entry_cldrk.delete(0, END)
    entry_total.delete(0, END)

def Total():
    try:a1=int(chck_bir.get())
    except:a1=0

    try:a2=int(chck_pul.get())
    except:a2=0

    try:a3=int(bf_bir.get())
    except:a3=0

    try:a4=int(bf_pul.get())
    except:a4=0

    try:a5=int(chck_kar.get())
    except:a5=0

    try:a6=int(roti.get())
    except:a6=0

    try:a7=int(raita.get())
    except:a7=0

    try:a8=int(cldrk.get())
    except:a8=0


    #define cost
    c1=270*a1
    c2=250*a2
    c3=350*a3
    c4=330*a4
    c5=300*a5
    c6=20*a6
    c7=50*a7
    c8=70*a8

    totalcost = c1+c2+c3+c4+c5+c6+c7+c8
    Total_bill.set(f"Rs. {totalcost:.2f}")


Label(text="BILL MANAGEMENT",  bg="lightblue", fg="black", font=("calibri", 33), width="300", height="2").pack()

#MENU CARD
f = Frame(root, bg="lightgreen", highlightbackground="black", highlightthickness=1, width=300, height=370)
f.place(x=10, y=118)

Label(f,text="Menu", font=("Gabriola",40, "bold"),fg="black",bg="lightgreen").place(x=80,y=0)

Label(f, font=("Lucida Calligraphy",10,"bold"), text="Chicken Biryani...Rs.270/plate",fg="black", bg="lightgreen").place(x=10,y=80)
Label(f, font=("Lucida Calligraphy",10,"bold"), text="Chicken Pulao...Rs.250/plate",fg="black", bg="lightgreen").place(x=10,y=110)
Label(f, font=("Lucida Calligraphy",10,"bold"), text="Beef Biryani...Rs.350/plate",fg="black", bg="lightgreen").place(x=10,y=140)
Label(f, font=("Lucida Calligraphy",10,"bold"), text="Beef Pulao...Rs.330/plate",fg="black", bg="lightgreen").place(x=10,y=170)
Label(f, font=("Lucida Calligraphy",10,"bold"), text="Chicken Karahi...Rs.300/plate",fg="black", bg="lightgreen").place(x=10,y=200)
Label(f, font=("Lucida Calligraphy",10,"bold"), text="Roti...Rs.20",fg="black", bg="lightgreen").place(x=10,y=230)
Label(f, font=("Lucida Calligraphy",10,"bold"), text="Raita...Rs.50",fg="black", bg="lightgreen").place(x=10,y=260)
Label(f, font=("Lucida Calligraphy",10,"bold"), text="Cold drink...Rs.70",fg="black", bg="lightgreen").place(x=10,y=290)


#BILL
f2 = Frame(root, bg="lightyellow", highlightbackground="black", highlightthickness=1, width=300,height=370)
f2.place(x=690,y=118)

Bill = Label(f2, text="Bill", font=('Calibri',20),bg="lightyellow")
Bill.place(x=120, y=10)


Total_bill = StringVar()

lbl_Total = Label(f2, font=('aria', 20, 'bold'), text="Total", width=16, fg="lightyellow", bg="black")
lbl_Total.place(x=0, y=50)

entry_total = Entry(f2, font=('aria', 20, 'bold'), textvariable=Total_bill, bd=6,width=15,bg="lightyellow")
entry_total.place(x=20, y=100)


#Entry Work
f1 = Frame(root,bd=5, height=370, width=300, relief=RAISED)
f1.pack()

chck_bir = StringVar()
chck_pul = StringVar()
bf_bir = StringVar()
bf_pul = StringVar()
chck_kar = StringVar()
roti = StringVar()
raita = StringVar()
cldrk = StringVar()


#Label
lbl_chck_bir = Label(f1, font=("aria",10,"bold"), text="Chicken Biryani",width=12, fg="black")
lbl_chck_pul = Label(f1, font=("aria",10,"bold"), text="Chicken Pulao",width=12, fg="black")
lbl_bf_bir = Label(f1, font=("aria",10,"bold"), text="Beef Biryani",width=12, fg="black")
lbl_bf_pul = Label(f1, font=("aria",10,"bold"), text="Beef Pulao",width=12, fg="black")
lbl_chck_kar = Label(f1, font=("aria",10,"bold"), text="Chicken karahi",width=12, fg="black")
lbl_roti = Label(f1, font=("aria",10,"bold"), text="roti",width=12, fg="black")
lbl_raita = Label(f1, font=("aria",10,"bold"), text="raita",width=12, fg="black")
lbl_cldrk = Label(f1, font=("aria",10,"bold"), text="Colddrink",width=12, fg="black")

lbl_chck_bir.grid(row=1, column=0)
lbl_chck_pul.grid(row=2, column=0)
lbl_bf_bir.grid(row=3, column=0)
lbl_bf_pul.grid(row=4, column=0)
lbl_chck_kar.grid(row=5, column=0)
lbl_roti.grid(row=6, column=0)
lbl_raita.grid(row=7, column=0)
lbl_cldrk.grid(row=8, column=0)


#Entry
entry_chck_bir = Entry(f1, font=("aria",20,"bold"), textvariable=chck_bir, bd=6, width=8, bg="lightpink")
entry_chck_pul = Entry(f1, font=("aria",20,"bold"), textvariable=chck_pul, bd=6, width=8, bg="lightpink")
entry_bf_bir = Entry(f1, font=("aria",20,"bold"), textvariable=bf_bir, bd=6, width=8, bg="lightpink")
entry_bf_pul = Entry(f1, font=("aria",20,"bold"), textvariable=bf_pul, bd=6, width=8, bg="lightpink")
entry_chck_kar = Entry(f1, font=("aria",20,"bold"), textvariable=chck_kar, bd=6, width=8, bg="lightpink")
entry_roti = Entry(f1, font=("aria",20,"bold"), textvariable=roti, bd=6, width=8, bg="lightpink")
entry_raita = Entry(f1, font=("aria",20,"bold"), textvariable=raita, bd=6, width=8, bg="lightpink")
entry_cldrk = Entry(f1, font=("aria",20,"bold"), textvariable=cldrk, bd=6, width=8, bg="lightpink")

entry_chck_bir.grid(row=1, column=1)
entry_chck_pul.grid(row=2, column=1)
entry_bf_bir.grid(row=3, column=1)
entry_bf_pul.grid(row=4, column=1)
entry_chck_kar.grid(row=5, column=1)
entry_roti.grid(row=6, column=1)
entry_raita.grid(row=7, column=1)
entry_cldrk.grid(row=8, column=1)

#buttons
btn_reset = Button(f1, bd=5, fg="black", bg="lightblue", font=("ariel",14,"bold"), width=10, text="Reset", command=Reset)
btn_reset.grid(row=9, column=0)

btn_total = Button(f1, bd=5, fg="black", bg="lightblue",font=("ariel", 14, 'bold'),width=10, text="Total", command=Total)
btn_total.grid(row=10,column=0)


root.mainloop()

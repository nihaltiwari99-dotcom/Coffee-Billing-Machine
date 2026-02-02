import tkinter
from idlelib.configdialog import font_sample_text
from tkinter import *
root = Tk()
root.title("Coffee Billing Machine")
root.minsize(1340, 570)
root.maxsize(1340, 570)

lbl = Label(root, text="             Welcome to Coffee House              ",font=("Arial",35,"bold"))
lbl.grid(row=0,column=0)


from PIL import Image,ImageTk
img = Image.open("TY.jpg")
img = img.resize((500,470))
photo = ImageTk.PhotoImage(img)
label1_photo = Label(root,image=photo)
label1_photo.grid(row=1,column=0,pady=10)

#entry text
lbl_text = Label(
    root,
    text="Life\n\tis like\na cup of\n\tcoffee\nit's all\n\tabout how\nyou make it\n\n\n\n\n\n\nA Project By - Nihal Tiwari",
    font=("Arial", 20, "bold"),  # Bold and readable
    justify="left",               # Align text to the left
    wraplength=500               # Wrap long lines
)
lbl_text.grid(row=1, column=1, padx=20, pady=10, sticky="n")

#Function to move to the next page
def next_page():
    global new_root,text_1
    root.withdraw()   #hiding the old window
    new_root = Toplevel(root)
    new_root.title("Place Order")
    new_root.minsize(1340,570)
    new_root.maxsize(1340, 570)

    # Label place your order
    lbl2 = Label(new_root, text="Order Window", font=("Arial", 35, "bold"))
    lbl2.grid(row=0, column=0, columnspan=2, pady=10)


# Previous page button
    def previous_page():
      root.deiconify()  #to unhide the hidden page
      new_root.destroy()

    but_previous = Button(new_root, text="Home", command=previous_page,bd=6,font=("Arial", 20),bg="lightgrey")
    but_previous.grid(row=0, column=0, sticky="nw", padx=10,pady=10)

# Next page for billing

    def next_2():
      global new_root2
      new_root.withdraw()
      new_root2 = Toplevel(new_root)
      new_root2.title("Billing")
      new_root2.minsize(1340, 570)
      new_root2.maxsize(1344, 570)

      Billing_Window = Label(new_root2, text="    Billing Window", font=("Arial", 35, "bold"))
      Billing_Window.grid(row=0,column=1,padx=50,pady=10)

      from PIL import Image, ImageTk
      img = Image.open("TY.jpg")
      img = img.resize((440, 440))
      photo = ImageTk.PhotoImage(img)
      label5_photo = Label(new_root2, image=photo)
      label5_photo.image = photo
      label5_photo.grid(row=1, column=2, padx=20, pady=10)

      #Function for pre , home and confirm
      def prv_func():
        new_root2.destroy()
        new_root.deiconify()

      def ho_fuc():
        new_root2.destroy()
        root.deiconify()

      but_pre = Button(new_root2, text="Previous",bd=6,font=("Arial", 15),bg="lightgrey",command=prv_func)
      but_pre.grid(row=0, column=0, sticky="ne",pady=10)

      but_ho = Button(new_root2, text="Home", bd=6, font=("Arial", 15), bg="lightgrey", command=ho_fuc)
      but_ho.grid(row=0, column=0, sticky="nw", pady=10, padx=10)


      #Frame for billing
      frame_cart_1 = Frame(new_root2, bg="skyblue", width=700, height=350, bd=6)  # (Set border around frame)
      frame_cart_1.grid(row=1, column=0, padx=20, pady=20, sticky="n")


      frame_cart_2 = Frame(new_root2, bg="yellow", width=400, height=350, bd=6)  # (Set border around frame)
      frame_cart_2.grid(row=1, column=1, padx=20, pady=20, sticky="n")


      text_3 = Text(frame_cart_1, height=15, width=20, font=("Arial", 16))
      text_3.grid(row=0, column=0, padx=10, pady=10)
      text_3.insert("1.0",text_1.get("1.0",END))
      text_3.insert("1.0", "YOUR ORDER\n\n")

      text_4 = Text(frame_cart_2,height=15,width=20,font=("Arial",16))
      text_4.grid(row=0, column=0, padx=10, pady=10)


      def payment_func():
          text_4.delete("1.0",END)
          total = 0
          coee = text_3.get("1.0", END).strip().split("\n") #strip() to remove last empty line
          pay_dic = {   #split("\n") to split text afterevery \n to get coffee name
              "Espresso 50 INR": 50,
              "Doppio 90 INR": 90,
              "Americano 150 INR": 150,
              "Cappuccino 180 INR": 180,
              "Latte 150 INR": 150,
              "Mocha 210 INR": 210,
              "Cortado 350 INR": 350,
              "Flat White 100 INR": 100,
              "Macchiato 200 INR": 200,
              "Con Panna 200 INR": 200,
              "Irish Coffee 550 INR": 550,
              "Affogato 415 INR": 415
          }
          for item in coee:
              if item in pay_dic:
                  total += pay_dic[item]
          CGST = 0.18 * total
          SGST = 0.18 * total
          text_4.insert(END, f"Amount = ₹ {total}\n")
          text_4.insert(END, f"SGST = + ₹ {SGST}\n")
          text_4.insert(END, f"CGST = + ₹ {CGST}\n")
          text_4.insert(END, f"Total = ₹ {total + CGST + SGST}\n")

          entry = Entry(frame_cart_2, width=20, bg="lightgrey", bd=3, fg="Black", font=("bold"))
          entry.grid(row=0, column=0,pady=100)
          entry.insert(0,"Have Coupon Code")

          def co_func(event):
            if entry.get() == "Have Coupon Code":
              entry.delete(0,END)
          entry.bind("<FocusIn>",co_func)


          def redeem_func():
            t = entry.get()
            if t=="NT30":
              entry.delete(0,END)
              entry.insert(0,"Coupon Code applied")
              entry.config(state="disabled")
              text_4.delete("end-2l", END)
              text_4.insert(END,f'\nNet Amount = ₹ {(total + CGST + SGST)*0.7}\n')

            elif t =="" or t=="Have Coupon Code":
                entry.delete(0, END)
                entry.insert(0, "Type Coupon Code")
                text_4.delete("end-2l", END)
                text_4.insert(END, f'\nNet Amount = ₹ {total + CGST + SGST}\n')
            else :
                entry.delete(0, END)
                text_4.delete("end-2l", END)
                entry.insert(0,"Invalid Coupon Code")




          but_redeem = Button(frame_cart_2, text="Redeem code", bd=6, font=("Arial", 8), bg="lightgrey",command=redeem_func)
          but_redeem.grid(row=1, column=0, sticky="se")

          from PIL import Image, ImageTk
          img = Image.open("TY.jpg")
          img = img.resize((440,440))
          photo = ImageTk.PhotoImage(img)
          label5_photo = Label(new_root2, image=photo)
          label5_photo.image = photo
          label5_photo.grid(row=1, column=2, padx=20, pady=10)





      bt_get = Button(frame_cart_1, text="Payment", bd=6, font=("Arial",8), bg="lightgrey", command=payment_func)
      bt_get.grid(row=1, column=0, sticky="se")







#Confirm button
    but3_next = Button(new_root, text="Next", command=next_2,bd=6,font=("Arial", 20),bg="lightgrey")
    but3_next.grid(row=0, column=1, sticky="ne", padx=120,pady=10)



# Frame for add to cart

    frame_cart = Frame(new_root, bg="skyblue",width=1000,height=500,bd=6) #(Set border around frame)
    frame_cart.grid(row=3,column=0,padx=10,pady=10)

    frame_des = Frame(new_root, bg="yellow",width=250,height=455,bd=6) #(Set border around frame)
    frame_des.grid(row=3, column=1, padx=10, pady=10)

#Coffee description on text
    text_2 = Text(frame_des, height=15, width=20, font=("Arial", 16))
    text_2.grid(row=0, column=0, padx=10, pady=10)
    text_2.insert("1.0","Hii.....😃\n\tWelcome to 🙏\nCoffee House 😀\n\nCoffee House is a cozy\nspot where rich aromas\nand great conversations come together. We serve freshly brewed coffee\nmade from carefully\nselected beans.☕✨")
#Function for description

    def show_des():
      cof = com.get()
      d = {
          "Espresso 50 INR": "A small amount of nearly boiling water forced under pressure through ground coffee beans",
          "Doppio 90 INR": "A Doppio is a double espresso in a cup. To create a double espresso all you need is two shots of espresso.",
          "Americano 150 INR": "Two-thirds of a cup with hot water\nOne shot of espresso over the hot water.",
          "Cappuccino 180 INR": "An espresso\nSteamed milk\n3 cm of foamed milk\nChocolate or cinnamon on top",
          "Latte 150 INR": "An espresso\nSteamed milk\nA latte is relatively similar to a cappuccino.",
          "Mocha 210 INR": "An espresso\nchocolate powder\nsteamed milk\naround 3 cm of milk foam.",
          "Cortado 350 INR": "An espresso\nRoughly equal amount of steamed milk.(Spanish)",
          "Flat White 100 INR": "An espresso\nsteamed milk",
          "Macchiato 200 INR": "An espresso with a dollop of milk foam\nDouble macchiato which is a doppio with a dollop of milk foam.",
          "Con Panna 200 INR": "An espresso\nWhipped cream on top.",
          "Irish Coffee 550 INR": "8 cl of espresso\n4 cl of whiskey\n3 cl fresh cream\n1 tsp of brown sugar.",
          "Affogato 415 INR": "One scoop of (vanilla) ice cream\nSingle or double espresso over it"
      }
      if cof in d:
        text_2.delete("1.0","end")
        text_2.insert("1.0",d[cof])
#Combobox
    from tkinter import ttk
    com = ttk.Combobox(frame_cart, width=55, height=80)
    com["values"] = ("Espresso 50 INR", "Doppio 90 INR", "Americano 150 INR","Cappuccino 180 INR","Latte 150 INR","Mocha 210 INR","Cortado 350 INR","Flat White 100 INR","Macchiato 200 INR","Con Panna 200 INR","Irish Coffee 550 INR","Affogato 415 INR")
    com["state"] = "readonly"
    com.grid(row=0, column=0, padx=10, pady=10)
    com.set("Espresso 50 INR")

#Button of Del and clear

    def clr_func():
      text_1.delete("1.0", "end")
      default_img = Image.open("TY.jpg")
      default_img = default_img.resize((250, 250))
      default_photo = ImageTk.PhotoImage(default_img)
      image_label.config(image=default_photo)
      image_label.image = default_photo

    def del_func():    #2l means moves cursor two lines above tkinder always has extra invisible lines
      text_1.delete("end-2l linestart", "end-1c")




    but1_Del = Button(frame_cart, text="Delete",bd=6, font=("Arial", 10), bg="lightgrey",command=del_func)
    but1_Del.grid(row=0, column=0,sticky="ne", padx=10, pady=10)

    but1_Clr = Button(frame_cart, text="Clear",bd=6, font=("Arial", 10), bg="lightgrey",command=clr_func)
    but1_Clr.grid(row=0, column=1, padx=10, pady=10)



#text below combox
    text_1 = Text(frame_cart, height=15, width=55, font=("Arial", 16))
    text_1.grid(row=1, column=0, padx=10, pady=10)


#function for entry in combox
    def combo_selected(event):
      text_1.insert(END, com.get() + "\n")
      show_img()
      show_des()
    com.bind("<<ComboboxSelected>>", combo_selected)


#function for photos
    image_label = Label(frame_cart, bg="skyblue")
    image_label.grid(row=1, column=1, padx=20, pady=10)
    default_img = Image.open("TY.jpg")
    default_img = default_img.resize((250, 250))
    default_photo = ImageTk.PhotoImage(default_img)
    image_label.config(image=default_photo)
    image_label.image = default_photo

    def show_img():
      coffee = com.get()
      img_dic = {
          "Espresso 50 INR": "espresso.jpg",
          "Doppio 90 INR": "doppio.jpg",
          "Americano 150 INR": "americano.jpg",
          "Cappuccino 180 INR": "cappuccino.jpg",
          "Latte 150 INR": "Latte.jpg",
          "Mocha 210 INR": "mocha.jpg",
          "Cortado 350 INR": "cortado.jpg",
          "Flat White 100 INR": "flat.jpg",
          "Macchiato 200 INR": "macchiato.jpg",
          "Con Panna 200 INR":"con panna.jpg",
          "Irish Coffee 550 INR":"irish coffee.jpg",
          "Affogato 415 INR":"affogato.jpg"
      }

      if coffee in img_dic:
          img = Image.open(img_dic[coffee])
          img = img.resize((250, 250))
          photo = ImageTk.PhotoImage(img)
          image_label.config(image=photo)
          image_label.image = photo



#Next page button
but1_next = Button(root, text="Next", command=next_page,bd=6,font=("Arial", 20),bg="lightgrey")
but1_next.grid(row=0,column=1,sticky="se",padx=10,pady=10)  #sticky northeast to stick but to north eastof the cell









#Exit button
def exit_func():
  root.destroy()
but_exit = Button(root, text="Exit", command=exit_func,bd=6,font=("Arial", 20),bg="lightgrey")
but_exit.grid(row=0,column=0,sticky="nw",padx=10,pady=10)  #sticky northeast to stick but to north eastof the cell
root.mainloop()
#!/usr/bin/env python
# coding: utf-8

# In[4]:


import tkinter as tk
from tkinter import messagebox
import os
from PIL import Image, ImageTk

BG = "#F8F5ED"
BROWN = "#493629"
BEIGE = "#E9DFCF"
GOLD = "#AD8956"
WHITE = "#FFFEFA"

root = tk.Tk()
root.title("RONA BORNEO")
root.geometry("1200x750")
root.configure(bg=BG)

# HEADER
header = tk.Frame(root, bg=BROWN, height=90)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(header, text="RONA BORNEO", font=("Georgia", 25, "bold"), fg=BG, bg=BROWN).pack(pady=(12, 0))

tk.Label(header, text="HANDCRAFT ORDERING SYSTEM", font=("Arial", 9), fg="#D9C5A5",bg=BROWN).pack()

# MAIN LAYOUT
main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=20, pady=20)

# LEFT - PRODUCT CATALOGUE
left = tk.Frame(main, bg=BG)
left.pack(side="left", fill="both", expand=True, padx=(0, 15))

tk.Label(left, text="OUR HANDCRAFT PRODUCTS", font=("Georgia", 20, "bold"), bg=BG,fg=BROWN).pack(anchor="w", pady=10)
catalogue = tk.Frame(left, bg=WHITE, highlightbackground="#E8DFD2", highlightthickness=1)
catalogue.pack(fill="both", expand=True)

import os
from PIL import Image, ImageTk

# PRODUCT INFORMATION
products = [
    ("Handmade Necklace", 20, "handmade_necklace.jpeg"),
    ("Bamboo Coin Bank", 15, "bamboo_coin_bank.jpeg"),
    ("Earing", 10, "earing.jpeg"),
    ("Bead Bracelet (Pink)", 12, "bead_bracelet_(pink).jpeg"),
    ("Bead Bracelet (Blue)", 12, "bead bracelet(blue).jpeg"),
    ("Pua Kumbu", 50, "pua_kumbu.jpeg"),
    ("Rattan Weaving", 45, "rattan_weaving.jpeg"),
    ("Round Woven Tray", 35, "round_woven_tray.jpeg"),
    ("Traditional Decorative Necklace", 48, "traditional_decorative_necklace.jpeg"),
    ("Traditional Handwoven Fabric", 150, "traditional_handwoven_fabric.jpeg")
]

# SCROLLABLE PRODUCT AREA
product_area = tk.Frame(catalogue, bg=WHITE)
product_area.pack(fill="both", expand=True, padx=10, pady=10)
product_canvas = tk.Canvas(product_area, bg=WHITE, highlightthickness=0)
product_canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(product_area, orient="vertical", command=product_canvas.yview)
scrollbar.pack(side="right", fill="y")
product_canvas.configure(yscrollcommand=scrollbar.set)
product_grid = tk.Frame(product_canvas, bg=WHITE)

window_id = product_canvas.create_window((0, 0), window=product_grid, anchor="nw")
product_grid.bind("<Configure>", lambda event: product_canvas.configure(scrollregion=product_canvas.bbox("all")))
product_canvas.bind("<Configure>", lambda event: product_canvas.itemconfigure(window_id, width=event.width))

# KEEP IMAGE REFERENCES
image_refs = []
cart_items = {}

def add_to_cart(name, price):
    if name in cart_items:
        cart_items[name]["quantity"] += 1
    else :
        cart_items[name] = {"price": price, "quantity": 1}
    update_cart()

def update_cart():
    for widget in cart_display.winfo_children():
        widget.destroy()
    total = 0

    for name, details in cart_items.items():
        price = details["price"]
        quantity = details["quantity"]
        subtotal = price * quantity
        total += subtotal

        tk.Label(cart_display, text=f"{name}\nRM {price:.2f} x {quantity} = RM {subtotal:.2f}", font=("Arial", 10), bg=BEIGE, fg=BROWN,
                 justify="left", anchor="w").pack(fill="x", pady=8)
        tk.Button(cart_display, text="REMOVE", bg="#C97868", fg="white", font=("Arial", 9, "bold"), relief="flat", cursor="hand2", 
                  command=lambda n=name: remove_from_cart(n)).pack(anchor="e", pady=3)

    if not cart_items:
        tk.Label(cart_display, text="Your cart is empty.", font=("Arial", 11), bg=BEIGE, fg="#887968").pack(pady=30)

    total_label.config(text=f"TOTAL: RM {total:.2f}")

def remove_from_cart(name):
    if name in cart_items:
        del cart_items[name]

    update_cart()

def checkout():
    if not cart_items:
        messagebox.showwarning("EMPTY CART!", "PLEASE ADD PRODUCT TO YOUR CART!")
        return

    checkout_window = tk.Toplevel(root)
    checkout_window.title("RONA BORNEO - Checkout")
    checkout_window.geometry("450x600")
    checkout_window.configure(bg=BEIGE)

    tk.Label(checkout_window, text="CUSTOMER INFORMATION", font=("Georgia", 18, "bold"), bg=BEIGE, fg=BROWN).pack(pady=20)

    tk.Label(checkout_window, text="Customer Name", bg=BEIGE, fg=BROWN, font=("Arial", 10, "bold")).pack(anchor="w", padx=30, pady=(10,3))
    name_entry = tk.Entry(checkout_window, font=("Arial", 11), relief="flat")
    name_entry.pack(fill="x", padx=30, ipady=8)

    tk.Label(checkout_window, text="Phone Number", bg=BEIGE, fg=BROWN, font=("Arial", 10, "bold")).pack(anchor="w", padx=30, pady=(15, 3))
    phone_entry = tk.Entry(checkout_window, font=("Arial", 11), relief="flat")
    phone_entry.pack(fill="x", padx=30, ipady=8)

    tk.Label(checkout_window, text="Delivery Address", bg=BEIGE, fg=BROWN, font=("Arial", 10, "bold")).pack(anchor="w", padx=30, pady=(15, 3))
    address_entry = tk.Entry(checkout_window, font=("Arial", 11), relief="flat")
    address_entry.pack(fill="x", padx=30, ipady=8)

    tk.Label(checkout_window, text="Fulfilment Method", bg=BEIGE, fg=BROWN, font=("Arial", 10, "bold")).pack(anchor="w", padx=30, pady=(15, 5))
    fulfilment_var = tk.StringVar(value="Delivery")

    tk.Radiobutton(checkout_window, text="Delivery", variable=fulfilment_var, value="Delivery", bg=BEIGE, fg=BROWN).pack(anchor="w", padx=30)

    tk.Radiobutton(checkout_window, text="Self Pickup", variable=fulfilment_var, value="Self Pickup", bg=BEIGE, fg=BROWN).pack(anchor="w", padx=30)

    tk.Label(checkout_window, text="Payment Method", bg=BEIGE, fg=BROWN, font=("Arial", 10, "bold")).pack(anchor="w", padx=30, pady=(15, 5))
    payment_var = tk.StringVar(value="QR Payment")

    payment_options = ["QR Payment", "E-Wallet", "Credit / Debit Card", "Cash on Delivery"]
    tk.OptionMenu(checkout_window, payment_var, *payment_options).pack(anchor="w", padx=30)

    tk.Button(checkout_window, text="PLACE ORDER", bg="#493629", fg="white", font=("Arial", 11, "bold"), relief="flat", cursor="hand2",
              command=lambda: place_order(checkout_window, name_entry.get(), phone_entry.get(), address_entry.get(), fulfilment_var.get(), 
                                          payment_var.get())).pack(fill="x", padx=30, pady=25, ipady=8)

# DISPLAY 10 PRODUCTS
for i, (name, price, filename) in enumerate(products):

    card = tk.Frame(product_grid, bg="#FFFEFA", highlightbackground="#E8DFD2", highlightthickness=1, width=210, height=230)
    card.grid(row=i // 3, column=i % 3, padx=10, pady=10, sticky="nsew")
    card.grid_propagate(False)
    image_path = os.path.join("static", filename)

    try:
        img = Image.open(image_path)
        img.thumbnail((145, 115))

        photo = ImageTk.PhotoImage(img, master=root)
        image_refs.append(photo)

        tk.Label(card, image=photo, bg="#FFFEFA").pack(pady=(10, 5))

    except Exception as e:
        tk.Label(card, text="Image not found", bg="#FFFEFA", fg="red").pack(pady=30)

    tk.Label(card, text=name, font=("Arial", 10, "bold"), bg="#FFFEFA", fg="#493629", wraplength=180).pack(pady=3)

    tk.Label(card, text=f"RM {price:.2f}", font=("Arial", 11, "bold"), bg="#FFFEFA", fg="#AD8956").pack(pady=3)

    tk.Button(card, text="ADD TO CART", bg="#493629", fg="white", font=("Arial", 9, "bold"), activebackground="#AD8956", 
              activeforeground="white",relief="flat", cursor="hand2", command=lambda n=name, p=price: add_to_cart(n,p)).pack(pady=5)

# RIGHT - SHOPPING CART
right = tk.Frame(main, bg=BEIGE, width=320, highlightbackground="#D9CBBB", highlightthickness=1)
right.pack(side="right", fill="y")
right.pack_propagate(False)

tk.Label(right, text="SHOPPING CART", font=("Georgia", 18, "bold"), bg=BEIGE, fg=BROWN).pack(pady=(25, 10))

cart_display = tk.Frame(right, bg=BEIGE)
cart_display.pack(fill="both", expand=True, padx=15, pady=10)

tk.Label(cart_display, text="Your cart is empty.", font=("Arial", 11), bg=BEIGE, fg="#887968").pack(pady=30)

total_label = tk.Label(right, text="TOTAL: RM 0.00", font=("Georgia", 15, "bold"), bg=BEIGE, fg=BROWN)
total_label.pack(pady=20)
checkout_button = tk.Button(right, text="PROCEED TO CHECKOUT", bg="#493629", fg="white", font=("Arial", 10, "bold"), relief="flat", 
                            cursor="hand2", command=checkout)
checkout_button.pack(fill="x", padx=15, pady=10)

tk.Button(right, text="CHECKOUT", bg=BROWN, fg="white", font=("Arial", 10, "bold"), padx=25, pady=12).pack(fill="x", padx=20, pady=10)

# FOOTER
tk.Label(root, text="RONA BORNEO | PRESERVING CULTURE THROUGH CRAFT", bg=BROWN, fg="#D9C5A5", pady=10).pack(fill="x")

def place_order(window, customer, phone, address, fulfilment, payment):

    if not customer.strip() or not phone.strip():
        messagebox.showwarning("Missing Information", "Please enter your name and phone number.")
        return

    if fulfilment == "Delivery" and not address.strip():
        messagebox.showwarning("Missing Address", "Please enter your delivery address.")
        return

    messagebox.showinfo(
        "Order Successful",
        f"Thank you, {customer}!\n\n"
        f"Phone: {phone}\n"
        f"Fulfilment: {fulfilment}\n"
        f"Payment: {payment}\n\n"
        "Your order has been placed successfully!")

    window.destroy()
root.mainloop()




# In[ ]:





# In[ ]:





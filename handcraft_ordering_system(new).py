#!/usr/bin/env python
# coding: utf-8

# In[1]:


from datetime import datetime
from abc import ABC, abstractmethod

# CUSTOMER

class Customer :
    def __init__(self, customer_id, name, phone_number, address):
        self.customer_id = customer_id
        self.name = name
        self.phone_number = phone_number
        self.address = address
        self.order = []

    def display_info(self):
        print("\n--- CUSTOMER INFORMATION ---")
        print("Customer Id :", self.customer_id)
        print("Name :", self.name)
        print("Phone :", self.phone_number)
        print("Address :", self.address)

    def place_order(self, order):
        self.order.append(order)
        print("Order placed successfully!")

# CATEGORY

class Category :
    def __init__(self, category_id, category_name):
        self.category_id = category_id
        self.category_name = category_name

    def display_category(self):
        print("Category :", self.category_name)

# PRODUCT

class Product :
    def __init__(self, product_id, product_name, price, stock, description):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.stock = stock
        self.description = description

    def display_product(self):
        print("\nProduct ID :", self.product_id)
        print("Product :", self.product_name)
        print("Price :RM ", self.price)
        print("Stock :", self.stock)
        print("Description :", self.description)

    def check_stock(self):
        return self.stock > 0

# ORDER DETAIL

class OrderDetail :
    def __init__(self, detail_id, product, product_price,quantity):
        self.detail_id = detail_id
        self.product = product
        self.quantity = quantity
        self.unit_price = product_price
        self.subtotal = self.calculate_subtotal()

    def calculate_subtotal(self):
        return self.unit_price * self.quantity

# ORDER

class Order :
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.order_date = datetime.now()
        self.order_time = self.order_date.time()
        self.order_status = "Pending"
        self.order_details = []
        self.customer = customer
        self.payment = None
        self.fulfilment = None
        self.receipt = None

    def create_order(self, detail):
        if not detail.product.check_stock():
            print("Product is out of stock!")
            return False

        if detail.quantity <= 0:
            print("Invalid quantity!")
            return False

        if detail.product.stock < detail.quantity:
            print("Insufficient stock!")
            return False

        detail.product.stock -= detail.quantity
        self.order_details.append(detail)
        return False

    def calculate_total(self):
        return sum(detail.subtotal for detail in self.order_details)

    def cancel_order(self):
        if self.order_status == "Pending":
            for detail in self.order_details:
                detail.product.stock += detail.quantity

                self.order_status = "Cancalled"
                print("Order cancelled successfully!")
            else :
                print("Order cannot be cancelled.")

    def display_order(self):
        print("\n====== ORDER DETAILS ======")
        print("Order Id :", self.order_id)
        print("Customer :", self.customer.name)
        print("Date :", self.order_date)
        print("Status :", self.order_status)

        for detail in self.order_details:
            print(detail.product.product_name, "x", detail.quantity, "= RM", detail.subtotal)

        print("Total : RM", self.calculate_total())

# PAYMENT

class Payment(ABC):
    def __init__(self, payment_id, amount, method):
        self.payment_id = payment_id
        self.payment_amount = amount
        self.payment_method = method
        self.payment_status = "Pending"
        self.payment_date = datetime.now().date()
        self.payment_time = datetime.now().time()

    @abstractmethod
    def make_payment(self):
        pass

    def verify_payment(self):
        return self.payment_status == "Successful"

    def confirm_payment(self):
        self.payment_status = "Successful"
        print("Payment confirmed!")

    def display_payment(self):
        print("\n--- PAYMENT DETAIL ---")
        print("Payment Id :", self.payment_id)
        print("Amount :RM", self.payment_amount)
        print("Method :", self.payment_method)
        print("Status :", self.payment_status)

# CARD PAYMENT

class CardPayment(Payment):
    def __init__(self, payment_id, amount, card_type, card_number):
        super().__init__(payment_id, amount, "Card")
        self.card_type = card_type
        self.card_number = card_number

    def make_payment(self):
        print("Processing card payment...")
        self.confirm_payment()
        return self.verify_payment()

    def verify_card(self):
        return len(self.card_number) >= 4

    def display_payment(self):
        super().display_payment()
        print("Card Type :", self.card_type)

# QR PAYMENT

class QRPayment(Payment):
    def __init__(self, payment_id, amount, qr_provider):
        super().__init__(payment_id, amount, "QR Payment")
        self.qr_provider = qr_provider
        self.transaction_id = payment_id

    def generate_qr(self):
        return f"QR-{self.payment_id}"

    def make_payment(self):
        print("Generating QR code :", self.generate_qr())
        self.confirm_payment()
        return self.verify_payment()

    def verify_qr(self):
        return self.verify_payment()

# EWALLET PAYMENT        
class EWalletPayment(Payment):
    def __init__(self, payment_id, amount, ewallet_provider, ewallet_type):
        super().__init__(payment_id, amount, "E-Wallet")
        self.ewallet_provider = ewallet_provider
        self.ewallet_type = ewallet_type
        self.transaction_id = payment_id

    def make_payment(self):
        print("Processing E-Wallet payment...")
        self.confirm_payment()
        return self.verify_payment()

    def verify_ewallet(self):
        return self.verify_payment()

# COD PAYMENT
class CODPayment(Payment):
    def __init__(self, payment_id, amount):
        super().__init__(payment_id, amount, "Cash on Delivery")
        self.cash_received = 0
        self.change = 0

    def make_payment(self):
        print("Payment will be collected upon delivery.")
        self.payment_status = "Pending"
        return True

    def calculate_change(self):
        self.change = self.cash_received - self.payment_amount
        return self.change

    def display_payment(self):
        super().display_payment()
        print("Cash Received :RM", self.cash_received)
        print("Change :RM", self.change)

# RECEIPT
class Receipt:
    def __init__(self, receipt_id, payment):
        self.receipt_id = receipt_id
        self.receipt_date = datetime.now().date()
        self.receipt_time = datetime.now().time()
        self.receipt_amount = payment.payment_amount
        self.receipt_file = f"receipt_{receipt_id}.txt"
        self.payment = payment

    def generate_receipt(self):
        content = ("========== PAYMENT RECEIPT ==========\n"
                   f"Receipt ID : {self.receipt_id}\n"
                   f"Date : {self.receipt_date}\n"
                   f"Time : {self.receipt_time}\n"
                   f"Payment ID : {self.payment.payment_id}\n"
                   f"Payment Method : {self.payment.payment_method}\n"
                   f"Amount : RM {self.receipt_amount:.2f}\n"
                   f"Status : {self.payment.payment_status}\n"
                   "======================================\n")

        with open(self.receipt_file, "w") as file:
            file.write(content)

        print(content)
        print("Receipt generated :", self.receipt_file)

# FULFILMENT ( PARENT CLASS )
class Fulfilment(ABC):
    def __init__(self, fulfilment_id, method, status, address ):
        self.fulfilment_id = fulfilment_id
        self.fulfilment_method = method
        self.fulfilment_status = status
        self.fulfilment_address = address

    def arrange_fulfilment(self):
        pass

    def update_status(self, status):
        self.fulfilment_status = status
        print("Fulfilment status :", status)

    def confirm_delivery(self):
        self.update_status("Delivered")

    def confirm_pickup(self):
        self.update_status("Picked Up")

class SelfPickup(Fulfilment):
    def __init__(self, fulfilment_id, location, date, time):
        super().__init__(fulfilment_id, "Self Pickup", "Pending", location)
        self.pickup_location = location
        self.pickup_date = date
        self.pickup_time = time

    def arrange_fulfilment(self):
        print("Self-pickup arranged!")
        print("Location :", self.pickup_location)
        print("Date :", self.pickup_date)
        print("Time :", self.pickup_time)

    def schedule_pickup(self):
        print("Pickeup scheduled successfully!")

class Delivery(Fulfilment):
    def __init__(self, fulfilment_id, address, date, time, fee):
        super().__init__(fulfilment_id, "Delivery", "Pending", address)
        self.delivery_address = address
        self.delivery_time = time
        self.delivery_date = date
        self.delivery_fee = fee
        self.rider = None

    def arrange_fulfilment(self):
        print("Delivery arranged!")
        print("Address :", self.delivery_address)
        print("Delivery Fee : RM", self.delivery_fee)

    def assign_rider(self, rider):
        self.rider = rider
        print("Rider assigned :", rider.rider_name)

    def track_delivery(self):
        print("Delivery status successfully!")

    def confirm_delivery(self):
        super().confirm_delivery()
        if self.rider:
            self.rider.confirm_delivery()

# RIDER
class Rider :
    def __init__(self, rider_id, rider_name, phone_number, vehicle_number, status):
        self.rider_id = rider_id
        self.rider_name = rider_name
        self.phone_number = phone_number
        self.vehicle_number = vehicle_number
        self.rider_status = status

    def accept_delivery(self):
        self.rider_status = "Assigned"
        print("Rider accepted delivery.")

    def update_delivery_status(self):
        self.rider_status = status
        print("Rider status :", status)

    def confirm_delivery(self):
        self.rider_status = "Completed"
        print("Rider confirmed delivery.")

# MAIN PROGRAM

def main():

    print("==============================")
    print(" HANDCRAFT ORDERING SYSTEM ")
    print("==============================")

    # create customer
    customer = Customer( 1, "Ali", "0112345678", "Kuching, Sarawak")
    customer.display_info()

    # create category
    category = Category(1, "Handmade Accessories")
    category.display_category()

    # create product
    product1 = Product(101, "Handmade Necklace", 20.00, 30, "Crafted from colourful beads and woven threads")
    product2 = Product(102, "Bamboo Coin Bank", 15.00, 25, "Handcrafted from natural bamboo")
    product3 = Product(103, "Earing", 10.00, 20, "Made from colourful glass beads")
    product4 = Product(104, "Bead Bracelet(Pink)", 12.00, 40, "Elegant bracelet crafted from pink beads")
    product5 = Product(105, "Bead Bracelet(Blue)", 12.00, 30, "Handmade bracelet decorated with beautiful blue beads")
    product6 = Product(106, "Pua Kumbu", 50.00, 100, "Handwoven textile made from cotton threads with traditional Iban patterns")
    product7 = Product(107, "Rattan Weaving", 45.00, 50, "Handwoven craft made from natural rattan fibers")
    product8 = Product(108, "Round Woven Tray", 35.00, 20, "Handwoven serving tray made from natural rattan fibers")
    product9 = Product(109, "Traditional Decorative Necklace", 48.00, 60, "Necklace adorned with traditional patterns and ornaments")
    product10 = Product(110, "Traditional Handwoven Fabric", 150.00, 50, "Handwoven textile featuring unique ethnic patterns")
    product1.display_product()
    product2.display_product()
    product3.display_product()
    product4.display_product()
    product5.display_product()
    product6.display_product()
    product7.display_product()
    product8.display_product()
    product9.display_product()
    product10.display_product()

    # create order
    order = Order(1001, customer)
    detail1 = OrderDetail(1, product10, 150.00, 10)
    detail2 = OrderDetail(2, product2, 15.00, 1)
    order.create_order(detail1)
    order.create_order(detail2)
    customer.place_order(order)
    order.display_order()

    # Select payment method
    print("\n--- PAYMENT METHOD ---")
    print("1. Card Payment")
    print("2. QR Payment")
    print("3. E-Wallet Payment")
    print("4. Cash on Delivery")

    choice = input("Choose payment method :")

    total = order.calculate_total()

    if choice == "1":
        payment = CardPayment(501, total, "Visa", "12345678")

    elif choice == "2":
        payment = QRPayment(502, total, "DuitNow")

    elif choice == "3":
        payment = EWalletPayment(503, total, "Touch 'n Go", "TNG")

    elif choice == "4":
        payment = CODPayment(504, total)

    else:
        print("Invalid payment method!")
        return

    order.payment = payment
    payment.make_payment()

    if isinstance(payment, CODPayment):
        print("Cash will be collected upon delivery")
    elif payment.verify_payment():
        print("Payment successful!")
        order.order_status = "Paid"

        receipt = Receipt(601, payment)
        order.receipt = receipt
        receipt.generate_receipt()

    # select fulfilment method
    print("\n--- FULFILMENT METHOD ---")
    print("1. Self Pickup")
    print("2. Delivery")

    fulfilment_choice = input("Choose fulfilment method :")

    if fulfilment_choice == "1":
        fulfilment = SelfPickup(701, "Unimas", "2026-12-02", "10:00 AM")
        fulfilment.schedule_pickup()
        fulfilment.arrange_fulfilment()

    elif fulfilment_choice == "2":
        fulfilment = Delivery(702, customer.address, "2/12/2026", "2:00 PM", 5.00)
        rider = Rider(801, "Delivery Rider", "01123567894", "QAD9977", "Available")
        fulfilment.assign_rider(rider)
        rider.accept_delivery()
        fulfilment.arrange_fulfilment()
        fulfilment.track_delivery()

    else:
        print("Invalid fulfilment method!")
        return

    order.fulfilment = fulfilment

    print("\n======================================")
    print("      ORDER SUMMARY    ")
    print("========================================")
    order.display_order()
    payment.display_payment()
    print("Fulfilment :", fulfilment.fulfilment_method)
    print("Thank you for ordering!")

if __name__== "__main__":
    main()



# In[ ]:





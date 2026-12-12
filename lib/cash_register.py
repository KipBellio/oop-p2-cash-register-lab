class CashRegister:
    def __init__(self, discount=0):
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")
            self._discount = 0  # Fallback so the object doesn't break

    def add_item(self, item, price, quantity):
        # Add price * quantity to total
        transaction_total = price * quantity
        self.total += transaction_total
        
        # Add item to items array (repeated by quantity)
        for _ in range(quantity):
            self.items.append(item)
            
        # Add object to previous transactions
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity
        })

    def apply_discount(self):
        if not self.previous_transactions:
            print("There is no discount to apply.")
            return

        # Apply discount percentage off from total
        discount_amount = self.total * (self.discount / 100)
        self.total -= discount_amount

        # Remove the last item of previous_transaction from array
        last_transaction = self.previous_transactions.pop()

        # Ensure items reflects correctly
        for _ in range(last_transaction["quantity"]):
            if last_transaction["item"] in self.items:
                self.items.remove(last_transaction["item"])

    def void_last_transaction(self):
        if not self.previous_transactions:
            return

        # Pop the last transaction
        last_transaction = self.previous_transactions.pop()
        
        # Subtract its total from self.total
        transaction_total = last_transaction["price"] * last_transaction["quantity"]
        self.total -= transaction_total

        # Remove the items from self.items
        for _ in range(last_transaction["quantity"]):
            if last_transaction["item"] in self.items:
                self.items.remove(last_transaction["item"])
import unittest


def process_orders(orders, inventory):
    successful_orders = []
    
    for order in orders:
        product = order["product"]
        quantity = order["quantity"]
        
        if product not in inventory:
            raise ValueError(f"Product '{product}' not found in inventory")
            
        if quantity > inventory[product]:
            raise ValueError(f"Not enough stock for '{product}'")
            
        inventory[product] -= quantity
        successful_orders.append(order)
        
    return successful_orders



class TestProcessOrders(unittest.TestCase):

   
    def test_product_not_in_inventory(self):
        inventory = {"apple": 10}
        orders = [{"product": "banana", "quantity": 5}] 
        
        with self.assertRaises(ValueError) as context:
            process_orders(orders, inventory)
            
        self.assertEqual(str(context.exception), "Product 'banana' not found in inventory")

    def test_insufficient_stock(self):
        inventory = {"apple": 3}
        orders = [{"product": "apple", "quantity": 5}] 
        
        with self.assertRaises(ValueError) as context:
            process_orders(orders, inventory)
            
        self.assertEqual(str(context.exception), "Not enough stock for 'apple'")

  
    def test_successful_order_processing(self):
        inventory = {"apple": 10, "orange": 5}
        orders = [
            {"product": "apple", "quantity": 3},
            {"product": "orange", "quantity": 2}
        ]
        
        result = process_orders(orders, inventory)
        
       
        self.assertEqual(inventory["apple"], 7)
        self.assertEqual(inventory["orange"], 3)
        
       
        self.assertEqual(result, orders)


if _name_ == "_main_":
    unittest.main()
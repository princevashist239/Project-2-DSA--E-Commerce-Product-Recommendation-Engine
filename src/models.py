"""
Data models for the E-Commerce Recommendation Engine.
Author: Prince
"""

class Product:
    def __init__(self, item_id: str, name: str, category: str, rating: float):
        self.item_id = item_id
        self.name = name
        self.category = category
        self.rating = rating

    def __repr__(self):
        return f"<Product {self.name} | Category: {self.category} | Rating: {self.rating}>"


class User:
    def __init__(self, user_id: str):
        self.user_id = user_id
        self.purchase_history = set()  # O(1) lookup for purchased items
        self.cart_items = set()        # O(1) lookup for cart items
        self.search_history = []       # Tracks recent category searches

    def __repr__(self):
        return f"<User {self.user_id}>"
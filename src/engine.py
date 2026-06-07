import heapq
from collections import defaultdict
from src.models import Product, User

class RecommendationEngine:
    def __init__(self):
        # HashMaps for O(1) data retrieval
        self.products = {} 
        self.users = {}
        # HashMap grouping products by category
        self.category_map = defaultdict(list) 

    def add_product(self, product: Product):
        """Stores product in HashMaps."""
        self.products[product.item_id] = product
        self.category_map[product.category].append(product.item_id)

    def add_user(self, user: User):
        """Stores user in HashMap."""
        self.users[user.user_id] = user

    def calculate_score(self, user: User, product_id: str) -> float:
        """Calculates the relevance score of a product for a specific user."""
        score = 0
        product = self.products[product_id]
        
        # Boost score if the product category matches user's recent searches
        if product.category in user.search_history:
            score += 10
            
        # Boost score based on global rating
        score += product.rating 
        
        # Boost if similar items are in cart (basic implementation)
        if product.category in [self.products[pid].category for pid in user.cart_items]:
            score += 5
            
        return score

    def get_top_n_recommendations(self, user_id: str, n: int = 3) -> list:
        """
        Returns top N recommendations using a Min-Heap (Priority Queue).
        Filters out already purchased products.
        """
        if user_id not in self.users:
            return []
            
        user = self.users[user_id]
        recommendations = [] # Min-Heap
        
        for pid in self.products:
            # Filter already purchased products
            if pid in user.purchase_history:
                continue
                
            score = self.calculate_score(user, pid)
            
            # Maintain a heap of size N to avoid sorting the entire catalog
            if len(recommendations) < n:
                heapq.heappush(recommendations, (score, pid))
            else:
                heapq.heappushpop(recommendations, (score, pid))
                
        # Sort final output descending by score
        return sorted(recommendations, key=lambda x: x[0], reverse=True)
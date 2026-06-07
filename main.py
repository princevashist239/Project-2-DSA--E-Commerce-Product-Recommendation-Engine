from src.models import Product, User
from src.engine import RecommendationEngine

def run_simulation():
    # Initialize the engine
    engine = RecommendationEngine()
    
    # 1. Product Dataset Creation
    print("Loading products into HashMaps...")
    engine.add_product(Product("P1", "Wireless Mouse", "Electronics", 4.5))
    engine.add_product(Product("P2", "Mechanical Keyboard", "Electronics", 4.8))
    engine.add_product(Product("P3", "Running Shoes", "Apparel", 4.2))
    engine.add_product(Product("P4", "Gaming Monitor", "Electronics", 4.7))
    engine.add_product(Product("P5", "Cotton T-Shirt", "Apparel", 4.0))
    engine.add_product(Product("P6", "Bluetooth Headphones", "Electronics", 4.6))

    # 2. User Interaction Creation
    print("Loading user interaction data...")
    user1 = User("U1")
    user1.search_history = ["Electronics"]
    user1.cart_items.add("P6")
    user1.purchase_history.add("P1") # User already bought the mouse
    
    engine.add_user(user1)

    # 3. Generate and Display Recommendations
    print("\n" + "="*50)
    print(" E-COMMERCE RECOMMENDATION ENGINE SIMULATION")
    print("="*50)
    
    print(f"\n[Target User]: {user1.user_id}")
    print(f"[Search History]: {user1.search_history}")
    print(f"[Items in Cart]: {user1.cart_items}")
    print(f"[Purchase History]: {user1.purchase_history}")
    
    print("\nCalculating Similarity Scores and Ranking candidates...")
    top_recs = engine.get_top_n_recommendations("U1", n=3)
    
    print("\n--- TOP RECOMMENDED PRODUCTS ---")
    if not top_recs:
        print("No recommendations available.")
    else:
        for rank, (score, pid) in enumerate(top_recs, start=1):
            product = engine.products[pid]
            print(f"{rank}. {product.name}")
            print(f"    Category: {product.category} | Rating: {product.rating} | AI Score: {score:.1f}")

if __name__ == "__main__":
    run_simulation()
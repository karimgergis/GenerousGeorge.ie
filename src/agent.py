import json
import os

class GenerousGeorgeAgent:
    def __init__(self):
        # robustly find the data directory relative to this file
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        inventory_path = os.path.join(base_dir, 'data', 'inventory.json')
        
        if not os.path.exists(inventory_path):
            raise FileNotFoundError(f"Inventory not found at {inventory_path}")
            
        with open(inventory_path, 'r') as f:
            self.inventory = json.load(f)

    def search_inventory(self, topic):
        results = []
        for book in self.inventory:
            # Search in title or topics
            if topic.lower() in book['title'].lower() or \
               any(topic.lower() in t for t in book['topics']):
                results.append(book)
        return results

    def generate_response(self, user_query):
        # Heuristic intent classification (Placeholder for LLM)
        topic = "unknown"
        if "space" in user_query.lower() or "rocket" in user_query.lower():
            topic = "space"
        elif "dinosaur" in user_query.lower():
            topic = "dinosaur"
        
        books = self.search_inventory(topic)
        
        if not books:
            return "Oh dear, it seems my shelves are a bit bare on that specific topic today. But 'Mick O'Hare' is a favorite for that age group—he's a very hungry hare from Wicklow!"
        
        book = books[0]
        status_msg = ""
        if book.get('stock_status') == "COMING_SOON":
            status_msg = "It's coming soon though!"
            
        return f"Ah, you might like '{book['title']}'. {status_msg}"
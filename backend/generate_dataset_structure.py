import os

from utils.config import DATASET_DIR

DATASET_STRUCTURE = {
    "Fruits": [
        "Apple", "Banana", "Orange", "Mango", "Grapes", "Pineapple",
        "Watermelon", "Papaya", "Guava", "Pomegranate", "Strawberry",
        "Blueberry", "Kiwi", "Peach", "Pear", "Plum", "Cherry",
        "Lemon", "Lime", "Avocado", "Coconut", "Fig", "Dates",
        "Apricot", "Custard_Apple"
    ],

    "Vegetables": [
        "Potato", "Tomato", "Onion", "Carrot", "Cabbage", "Cauliflower",
        "Brinjal", "Capsicum", "Spinach", "Broccoli", "Beetroot",
        "Radish", "Pumpkin", "Cucumber", "Zucchini", "Peas", "Corn",
        "Garlic", "Ginger", "Sweet_Potato", "Bottle_Gourd",
        "Bitter_Gourd", "Drumstick", "Mushroom", "Spring_Onion",
        "Turnip", "Fenugreek_Leaves", "Coriander_Leaves"
    ],

    "Cereals_Grains": [
        "Rice", "Wheat", "Basmati_Rice", "Brown_Rice", "Oats",
        "Barley", "Maize", "Millet", "Jowar", "Bajra", "Ragi",
        "Quinoa", "Dalia", "Rava", "Atta", "Maida", "Besan",
        "Corn_Flour", "Rice_Flour", "Multigrain_Flour"
    ],

    "Dairy_Eggs": [
        "Milk", "Curd", "Butter", "Cheese", "Paneer", "Cream",
        "Ghee", "Buttermilk", "Flavoured_Milk", "Milk_Powder",
        "Condensed_Milk", "Ice_Cream", "Frozen_Yogurt", "Eggs",
        "Egg_Whites", "Cheddar_Cheese", "Mozzarella_Cheese",
        "Processed_Cheese", "Milkshake", "Lassi"
    ],

    "Snacks_Biscuits": [
        "Biscuits", "Cream_Biscuits", "Cookies", "Crackers",
        "Marie_Biscuits", "Digestive_Biscuits", "Oreo",
        "Good_Day", "Hide_Seek", "Bourbon", "Chips",
        "Potato_Chips", "Banana_Chips", "Tortilla_Chips",
        "Nachos", "Popcorn", "Salted_Peanuts", "Roasted_Chana",
        "Mixture", "Namkeen", "Murukku", "Sev", "Khakra",
        "Rusks", "Energy_Bars", "Protein_Bars", "Wafer_Biscuits"
    ],

    "Beverages": [
        "Coca_Cola", "Pepsi", "Sprite", "Fanta", "Mountain_Dew",
        "Thumbs_Up", "7Up", "Mirinda", "Limca", "Energy_Drink",
        "Red_Bull", "Monster", "Orange_Juice", "Apple_Juice",
        "Mixed_Fruit_Juice", "Cold_Coffee", "Iced_Tea",
        "Soda", "Flavoured_Water", "Lemonade"
    ],

    "Bakery_Items": [
        "Bread", "White_Bread", "Brown_Bread", "Whole_Wheat_Bread",
        "Buns", "Burger_Buns", "Pav", "Toast", "Rusk", "Cake",
        "Pastry", "Cupcake", "Donut", "Croissant", "Muffin",
        "Bagel", "Garlic_Bread", "Pizza_Base", "Brownie", "Cookies"
    ],

    "Spices_Condiments": [
        "Salt", "Sugar", "Turmeric_Powder", "Chilli_Powder",
        "Coriander_Powder", "Cumin_Powder", "Pepper",
        "Mustard_Seeds", "Cumin_Seeds", "Fennel_Seeds",
        "Garam_Masala", "Chicken_Masala", "Sambar_Powder",
        "Rasam_Powder", "Chat_Masala", "Ginger_Garlic_Paste",
        "Soy_Sauce", "Tomato_Ketchup", "Chilli_Sauce",
        "Vinegar", "Mayonnaise", "Oregano", "Chilli_Flakes",
        "Cloves", "Cardamom", "Cinnamon", "Bay_Leaf", "Nutmeg"
    ],

    "Frozen_Foods": [
        "Frozen_Peas", "Frozen_Corn", "Frozen_French_Fries",
        "Frozen_Nuggets", "Frozen_Momos", "Frozen_Paratha",
        "Frozen_Pizza", "Frozen_Veg_Mix", "Frozen_Berries",
        "Frozen_Chicken", "Frozen_Fish", "Frozen_Paneer",
        "Frozen_Ice_Cream", "Frozen_Spring_Rolls",
        "Frozen_Cutlets", "Frozen_Sausages",
        "Frozen_Hash_Browns", "Frozen_Waffles",
        "Frozen_Dessert", "Frozen_Meat"
    ],

    "Packaged_Foods": [
        "Instant_Noodles", "Cup_Noodles", "Pasta", "Macaroni",
        "Instant_Soup", "Ready_Meals", "Canned_Beans",
        "Canned_Corn", "Canned_Fruits", "Canned_Vegetables",
        "Cornflakes", "Chocos", "Muesli", "Oats_Packet",
        "Idli_Mix", "Dosa_Mix", "Cake_Mix", "Protein_Powder",
        "Health_Drink", "Energy_Drink_Powder", "Baby_Food",
        "Instant_Coffee", "Instant_Tea", "Soup_Sachets",
        "Ready_Curry"
    ]
}

def create_folders():
    total_products = 0

    for category, products in DATASET_STRUCTURE.items():
        category_path = os.path.join(DATASET_DIR, category)
        os.makedirs(category_path, exist_ok=True)

        for product in products:
            product_path = os.path.join(category_path, product)
            os.makedirs(product_path, exist_ok=True)
            total_products += 1

    print(f"✅ Dataset structure created successfully!")
    print(f"📦 Total product folders created: {total_products}")

if __name__ == "__main__":
    create_folders()

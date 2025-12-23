# utils/text_rules.py

"""
Rule-based text classifier
Priority:
1. Branded / multi-word products
2. Specific items
3. Generic categories
"""

# keyword : (product_name, category)
RULES = {
    # 🔥 Branded biscuits (HIGH PRIORITY)
    "good day": ("Good Day Biscuits", "Snacks & Biscuits"),
    "britannia": ("Britannia Biscuits", "Snacks & Biscuits"),
    "oreo": ("Oreo Biscuits", "Snacks & Biscuits"),

    # 🥛 Dairy
    "milk": ("Milk", "Dairy & Eggs"),
    "cheese": ("Cheese", "Dairy & Eggs"),
    "egg": ("Eggs", "Dairy & Eggs"),

    # 🍎 Fruits
    "apple": ("Apple", "Fruits"),
    "banana": ("Banana", "Fruits"),
    "orange": ("Orange", "Fruits"),

    # 🥔 Vegetables
    "tomato": ("Tomato", "Vegetables"),
    "potato": ("Potato", "Vegetables"),

    # 🧃 Beverages
    "pepsi": ("Pepsi", "Beverages"),
    "coke": ("Coke", "Beverages"),
    "cola": ("Cola", "Beverages"),
    "juice": ("Juice", "Beverages"),

    # 🍞 Bakery / Snacks
    "bread": ("Bread", "Bakery Items"),
    "biscuit": ("Biscuits", "Snacks & Biscuits"),
    "chips": ("Chips", "Snacks & Biscuits"),

    # 🌾 Cereals
    "rice": ("Rice", "Cereals & Grains"),
    "wheat": ("Wheat", "Cereals & Grains"),

    # 🌶️ Spices
    "masala": ("Masala", "Spices & Condiments"),
    "spice": ("Spices", "Spices & Condiments"),

    # ❄️ Frozen / Packaged
    "frozen": ("Frozen Food", "Frozen Foods"),
    "noodles": ("Noodles", "Packaged Foods"),
}

def classify_text(text: str):
    """
    Input:
        text (str)

    Returns:
        product_name (str | None)
        category (str | None)
        confidence (float | None)
    """
    if not text:
        return None, None, None

    text = text.lower()

    # IMPORTANT: check longer keywords first
    for keyword in sorted(RULES.keys(), key=len, reverse=True):
        if keyword in text:
            product, category = RULES[keyword]
            return product, category, 0.90

    return None, None, None

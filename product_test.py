products = [
    {
        "name": "Samsung Galaxy S24",
        "price": 59999,
        "rating": 4.5,
        "availability": True
    },
    {
        "name": "iPhone 16",
        "price": 69999,
        "rating": 4.8,
        "availability": True
    },
    {
        "name": "OnePlus 13",
        "price": 54999,
        "rating": 4.6,
        "availability": False
    }
]

for product in products:
    print("-------------------------")
    print("Name:", product["name"])
    print("Price:", product["price"])
    print("Rating:", product["rating"])
    print("Available:", product["availability"])

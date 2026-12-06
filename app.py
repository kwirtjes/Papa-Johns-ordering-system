from flask import Flask, render_template, request

app = Flask(__name__)

# Menu collections keep the available choices and prices in one place.
MENU = {
    "pizzas": {
        "Cheese": 10.00,
        "Pepperoni": 11.00,
        "Sausage": 11.00,
    },
    "drinks": {
        "Pepsi": 2.00,
        "Mountain Dew": 2.00,
    },
    "sides": {
        "Breadsticks": 4.00,
        "Garlic Knots": 4.00,
    },
}


class Pizza:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Drink:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Side:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self, pizza, drink, side):
        self.pizza = pizza
        self.drink = drink
        self.side = side

    def total(self):
        return self.pizza.price + self.drink.price + self.side.price


@app.route("/", methods=["GET", "POST"])
def home():
    order = None
    error = None

    if request.method == "POST":
        pizza_name = request.form.get("pizza")
        drink_name = request.form.get("drink")
        side_name = request.form.get("side")

        # Validate every selection against the menu before creating an order.
        if (pizza_name not in MENU["pizzas"]
                or drink_name not in MENU["drinks"]
                or side_name not in MENU["sides"]):
            error = "Please choose one pizza, one drink, and one side."
        else:
            pizza = Pizza(pizza_name, MENU["pizzas"][pizza_name])
            drink = Drink(drink_name, MENU["drinks"][drink_name])
            side = Side(side_name, MENU["sides"][side_name])
            order = Order(pizza, drink, side)

    return render_template("index.html", menu=MENU, order=order, error=error)


if __name__ == "__main__":
    app.run(debug=True)

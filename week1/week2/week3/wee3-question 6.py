"""
Program: Dish and Cookbook Management System

Description:
This program defines two classes:
    1. Dish:
        - Represents a dish with attributes:
          dish_id, dish_name, ingredients, instructions

    2. Cookbook:
        - Manages a collection of Dish objects
        - Allows adding and displaying dishes
"""

# =========================
# DISH CLASS
# =========================

class Dish:
    """
    Class representing a dish.
    """

    def __init__(self, dish_id, dish_name, ingredients, instructions):
        # Initialize dish attributes
        self.dish_id = dish_id
        self.dish_name = dish_name
        self.ingredients = ingredients
        self.instructions = instructions


# =========================
# COOKBOOK CLASS
# =========================

class Cookbook:
    """
    Class to manage a collection of dishes.
    """

    def __init__(self):
        # List to store dishes
        self.dishes = []

    def add_dish(self, dish):
        # Add dish object to list
        self.dishes.append(dish)

    def show(self):
        # Display all dishes
        print("\n===== COOKBOOK =====\n")
        for dish in self.dishes:
            print(f"ID          : {dish.dish_id}")
            print(f"Name        : {dish.dish_name}")
            print(f"Ingredients : {dish.ingredients}")
            print(f"Instructions: {dish.instructions}")
            print("-" * 30)


# =========================
# OBJECT CREATION
# =========================

food = Cookbook()

# Example dish
d1 = Dish(1, "Cake", "Flour, Sugar", "Bake it")

# Add dish to cookbook
food.add_dish(d1)

# Display dishes
food.show()
    

    

        
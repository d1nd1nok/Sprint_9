from faker import Faker

fake = Faker()


def generate_user_data():
    return {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "username": fake.user_name(),
        "email": fake.email(),
        "password": "Test" + fake.lexify("??????") + "1!"
    }


def generate_recipe_data():
    return {
        "name": "Тестовый рецепт " + fake.lexify("?????"),
        "cooking_time": fake.random_int(min=1, max=120),
        "description": fake.text(max_nb_chars=100),
        "ingredient": "молоко",
        "ingredient_amount": fake.random_int(min=1, max=500),
    }

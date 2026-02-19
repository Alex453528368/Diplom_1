from praktikum.database import Database
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDataBase:

    """ Тест на получение доступных булочек """
    def test_get_available_buns(self):
        # создаём базу данных
        database = Database()
        # получаем список булочек
        available_buns = database.available_buns()
        # проверяем количество булочек
        assert len(available_buns) == 3

    """ Тест на получение доступных ингредиентов """
    def test_get_available_ingredients(self):
        # создаём базу данных
        database = Database()
        # получаем список ингредиентов
        available_ingredients = database.available_ingredients()
        # проверяем количество ингредиентов
        assert len(available_ingredients) == 6

    """ Тест на получение доступных соусов """
    def test_get_quantity_available_sauces(self):
        # создаём базу данных
        database = Database()
        # получаем список ингредиентов
        ingredients = database.available_ingredients()
        # фильтруем соусы
        sauces = [i for i in ingredients if i.get_type() == INGREDIENT_TYPE_SAUCE]
        # проверяем количество соусов
        assert len(sauces) == 3

    """ Тест на получение доступных начинок """
    def test_get_quantity_available_fillings(self):
        # создаём базу данных
        database = Database()
        # получаем список ингредиентов
        ingredients = database.available_ingredients()
        # фильтруем начинки
        fillings = [i for i in ingredients if i.get_type() == INGREDIENT_TYPE_FILLING]
        # проверяем количество начинок
        assert len(fillings) == 3

    """ Тест на получение цен на ингредиенты """
    def test_get_available_ingredients_prices(self):
        # создаём базу данных
        database = Database()
        # получаем список ингредиентов
        ingredients = database.available_ingredients()
        # формируем словарь имя → цена
        prices = {i.get_name(): i.get_price() for i in ingredients}
        # проверяем цену конкретного ингредиента
        assert prices['hot sauce'] == 100

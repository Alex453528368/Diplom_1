import praktikum.ingredient_types
from unittest.mock import Mock
from praktikum.burger import Burger, Bun
from praktikum.database import Database

class TestBurger:

    """ Тест проверяет, что булка корректно устанавливается в бургер """
    def test_set_buns(self):
        # создаём бургер
        burger = Burger()
        # создаём булку
        bun = Bun('Name_bun', 100.0)
        # устанавливаем булку
        burger.set_buns(bun)
        # проверяем, что булка сохранилась
        assert burger.bun == bun

    """ Тест проверяет добавление ингредиента через mock """
    def test_add_ingredient(self):
        burger = Burger()
        # создаём mock-ингредиент
        mock_ingredient = Mock()
        mock_ingredient.get_name.return_value = 'Name_bun'
        mock_ingredient.get_price.return_value = 9.0
        mock_ingredient.get_type.return_value = (
            praktikum.ingredient_types.INGREDIENT_TYPE_FILLING
        )
        # добавляем ингредиент
        burger.add_ingredient(mock_ingredient)
        # проверяем, что данные ингредиента корректно сохраняются
        assert burger.ingredients[0].get_price() == 9.0
        assert burger.ingredients[0].get_name() == 'Name_bun'
        assert burger.ingredients[0].get_type() == (
            praktikum.ingredient_types.INGREDIENT_TYPE_FILLING
        )

    """ Тест проверяет удаление ингредиента по индексу """
    def test_remove_ingredient(self):
        burger = Burger()
        mock_ingredient = Mock()
        # добавляем ингредиент
        burger.add_ingredient(mock_ingredient)
        # удаляем его
        burger.remove_ingredient(0)
        # список должен стать пустым
        assert len(burger.ingredients) == 0

    """ Тест проверяет перемещение ингредиента внутри списка """
    def test_move_ingredient(self):
        burger = Burger()
        # создаём три mock-ингредиента
        mock_ing1 = Mock()
        mock_ing2 = Mock()
        mock_ing3 = Mock()
        # добавляем их в бургер
        burger.add_ingredient(mock_ing1)
        burger.add_ingredient(mock_ing2)
        burger.add_ingredient(mock_ing3)
        # перемещаем первый элемент в конец
        burger.move_ingredient(0, 2)
        # проверяем, что порядок изменился корректно
        assert burger.ingredients == [mock_ing2, mock_ing3, mock_ing1]

    """ Тест проверяет корректный расчёт цены бургера """
    def test_get_price(self):
        burger = Burger()
        database = Database()
        # устанавливаем булку
        burger.set_buns(database.available_buns()[0])
        # добавляем ингредиенты
        burger.add_ingredient(database.available_ingredients()[0])
        burger.add_ingredient(database.available_ingredients()[3])
        # проверяем итоговую цену
        assert burger.get_price() == 400.0

    """ Тест проверяет корректное формирование чека """
    def test_get_receipt(self):
        burger = Burger()
        database = Database()
        # собираем бургер
        burger.set_buns(database.available_buns()[0])
        burger.add_ingredient(database.available_ingredients()[0])
        burger.add_ingredient(database.available_ingredients()[3])
        # ожидаемый текст чека
        expected_receipt = "(==== black bun ====)\n" \
                           "= sauce hot sauce =\n" \
                           "= filling cutlet =\n" \
                           "(==== black bun ====)\n\n" \
                           "Price: 400"
        # проверяем совпадение строки чека
        assert expected_receipt == burger.get_receipt()

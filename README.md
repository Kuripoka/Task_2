# Stellar Burgers API Test Suite (Task_2)

**Структура проекта**
<sub>Файл conftest.py содержит фикстуры для создания и удаления пользователей, а также для параметризации данных</sub>
<sub>Файл data.py содержит статические данные тестов: пользователя, ингредиентов и невалидные варианты данных</sub>
<sub>Файл helpers.py содержит генераторы случайных строк для email, пароля, имени и полных данных пользователя</sub>
<sub>Файл urls.py содержит базовый URL и эндпоинты API</sub>
<sub>Директория methods содержит классы методов: AuthMethods (регистрация, логин, удаление, обновление) и OrdersMethods (создание, получение заказов)</sub>
<sub>Директория tests содержит тестовые сценарии: отдельная подпапка для каждого модуля (auth_tests, orders_tests)</sub>

**Перечень реализованных тестов**
tests/auth_tests/test_user_register.py (5 тестов)
1. test_register_unique_user - успешная регистрация пользователя
2. test_register_duplicate_user - ошибка при регистрации дубликата пользователя
3. test_register_missing_field (x3 параметризация) - ошибка при отсутствии email, пароля или имени

tests/auth_tests/test_user_authorize.py (3 теста)
1. test_login_success - успешная авторизация
2. test_login_wrong_email - ошибка при неверном email
3. test_login_wrong_password - ошибка при неверном пароле

tests/auth_tests/test_user_change_data.py (7 тестов)
1. test_update_user_with_auth (x3 параметризация) - обновление email, имени, пароля с авторизацией
2. test_update_user_without_auth (x3 параметризация) - ошибка при обновлении без авторизации
3. test_update_user_already_used_email - ошибка при попытке использования занятого email

tests/orders_tests/test_orders_creation.py (4 теста)
1. test_create_order_with_auth - создание заказа с авторизацией (200)
2. test_create_order_without_auth - создание заказа без авторизации (200)
3. test_create_order_without_ingredients - ошибка при создании без ингредиентов (400)
4. test_create_order_with_invalid_ingredient_hash - ошибка при невалидном хеше ингредиента (400)

tests/orders_tests/test_orders_list.py (2 теста)
1. test_get_user_orders_with_auth - получение списка заказов авторизованного пользователя
2. test_get_user_orders_without_auth - ошибка при попытке получить заказы без авторизации
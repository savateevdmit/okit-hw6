# Дополнительная проверка tests/

Обе команды выполнены отдельно от проверок `src/`, без фильтров. Здесь инструменты сигнализируют о конструкциях, которые надо оценивать в контексте теста.

## Vulture

`python -m vulture tests`, исходный и финальный запуски вернули код 3.

| Сигнал | До | После | Что это значит |
| --- | ---: | ---: | --- |
| `encoded_password` | 28 | 0 | Вычислялась строка, которую тест не использовал. Лишние присваивания удалены. |
| `encodedIncorrect` | 3 | 0 | Заготовка для мока оставалась без читателя. Удалена. |
| `manager` | 1 | 0 | Неиспользуемая локальная переменная. Удалена вместе с лишней тестовой заготовкой `data_source`. |
| `activeSession` | 1 | 0 | Опечатка создавала отдельное поле. Теперь тест задаёт `active_session` и проверяет отказ при отсутствии записи в менеджере. |
| `server_for_tests` | 1 | 0 | Фикстуру вызывал pytest. В новой версии фикстура сервера явно передаётся параметром. |
| `return_value` | 78 | 85 | Динамическая настройка `unittest.mock`. Значение читается, когда клиент вызывает мок. |
| `side_effect` | 5 | 2 | Мок возвращает ответы или ошибки по очереди. Для локального отказа от лишней последовательности избавился и проверяю число вызовов. |
| `status_code` | 0 | 0 | Поле `requests.Response` читает `raise_for_status()`. В тесте задан успешный HTTP-статус. |
| `_content` | 0 | 1 | Тело тестового `requests.Response` читается через его свойство `text`. |

<details>
<summary>До исправлений. Полный вывод Vulture</summary>

```text
tests\ru\hse\client\TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)
```

</details>

<details>
<summary>После исправлений. Полный вывод Vulture</summary>

```text
tests\ru\hse\client\TestRegression.py:20: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestRegression.py:21: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestRegression.py:49: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestRegression.py:62: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestRegression.py:66: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestRegression.py:80: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestRegression.py:94: unused attribute '_content' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:24: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:91: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:125: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:168: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:171: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:197: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:200: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:236: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:239: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:419: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:422: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:42: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:87: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:139: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:175: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:176: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:267: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:310: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:24: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:55: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:80: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:83: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:86: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:110: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:143: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:146: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:202: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:205: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:233: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:236: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:264: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:267: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:24: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:54: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:57: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:99: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:102: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:138: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:141: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:165: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:168: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:171: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:196: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:199: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:202: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:237: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:240: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:243: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:246: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:249: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:289: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:327: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:330: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:331: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:362: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:365: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:398: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:401: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:404: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:430: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:433: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:436: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:439: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:465: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:468: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:471: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:504: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:507: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:510: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:513: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:516: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:554: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:557: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:595: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:598: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:599: unused attribute 'return_value' (60% confidence)
```

</details>

## Bandit

`python -m bandit -r tests -f json`, исходный и финальный запуски вернули код 1. Ниже приведено число сообщений и строки, на которые указывает анализатор.

| Правило | До | После | Что это значит |
| --- | ---: | ---: | --- |
| `B101` | 142 | 186 | `assert` здесь задаёт проверку pytest. При обычном запуске он нужен для результата теста. |
| `B105` | 33 | 33 | Пароли вроде `somePassword` и `wrongPassword` придуманы для моков и временных тестовых аккаунтов. |
| `B110` | 2 | 0 | Проглатывание ошибок действительно ослабляло тест. Теперь `pytest.raises` требует нужное исключение, дальше сверяется его код и вызов источника. |
| `B311` | 2 | 0 | Случайные числа использовались для имени, без требования секретности. Перешёл на UUID, чтобы повторные запуски практически не пересекались по логинам. |
| `B404` | 1 | 2 | Фикстура запускает Java-сервер из проекта. `CompletedProcess` нужен, чтобы в тесте подставить результат запуска ping. |
| `B603` | 1 | 1 | Фикстура передаёт Java фиксированные аргументы списком. Они состоят из флага `-jar` и пути к серверу в проекте. |
| `B607` | 1 | 0 | Теперь фикстура находит Java через `shutil.which` и использует абсолютный путь. |

<details>
<summary>Исходная копия. Файлы и строки Bandit</summary>

```text
B101 tests/ru/hse/client/TestServerClientSystem.py: 80, 81, 96, 97
B101 tests/ru/hse/client/TestServerlessAccountManagerAuth.py: 35, 36, 37, 62, 63, 67, 68, 91, 92, 93, 94, 95, 119, 120, 122, 124, 125, 148, 149, 173, 174, 176, 177, 178, 202, 203, 205, 206, 207, 220, 221, 222, 224, 235, 236, 237, 239, 250, 251, 252, 254, 269, 270, 272, 274, 276, 290, 291, 292, 293, 294, 307, 308, 309, 310, 311, 338, 339, 340, 341, 342
B101 tests/ru/hse/client/TestServerlessAccountModuleData.py: 27, 28, 29, 49, 50, 51, 52, 53, 81, 82, 83, 97, 98, 99, 120, 121, 122, 149, 150, 151, 152, 153, 180, 183, 186, 201, 204, 207, 228, 229, 230, 231, 232, 260, 261, 262, 272
B101 tests/ru/hse/client/TestServerlessClientIntegrationAuth.py: 36, 37, 62, 86, 111, 136, 137, 138, 157, 158, 159, 180, 207, 208, 236, 237, 238
B101 tests/ru/hse/client/TestServerlessClientIntegrationData.py: 38, 66, 67, 100, 101, 123, 147, 176, 177, 212, 242, 281, 306, 307, 308, 333, 364, 392, 393, 426, 457, 459, 499
B105 tests/ru/hse/client/TestServerlessAccountManagerAuth.py: 20, 42, 75, 100, 132, 156, 184, 317
B105 tests/ru/hse/client/TestServerlessClientIntegrationAuth.py: 22, 47, 67, 91, 117, 143, 164, 189, 213
B105 tests/ru/hse/client/TestServerlessClientIntegrationData.py: 21, 43, 77, 106, 128, 152, 183, 222, 252, 286, 313, 338, 370, 399, 436, 470
B110 tests/ru/hse/client/TestServerClientSystem.py: 53, 65
B311 tests/ru/hse/client/TestServerClientSystem.py: 73, 87
B404 tests/ru/hse/client/TestServerClientSystem.py: 5
B603 tests/ru/hse/client/TestServerClientSystem.py: 35
B607 tests/ru/hse/client/TestServerClientSystem.py: 35
```

</details>

<details>
<summary>После исправлений. Файлы и строки Bandit</summary>

```text
B101 tests/ru/hse/client/TestRegression.py: 35, 40, 41, 42, 48, 54, 56, 70, 71, 73, 74, 85, 86, 97, 98, 99, 100, 101, 106, 107, 114, 127, 129, 131, 134, 155, 157, 158, 159
B101 tests/ru/hse/client/TestServerClientSystem.py: 93, 100, 101, 102, 108, 109, 112, 113, 114, 119, 120, 121, 122, 123, 124
B101 tests/ru/hse/client/TestServerlessAccountManagerAuth.py: 35, 36, 37, 64, 67, 73, 76, 104, 107, 108, 111, 114, 144, 147, 150, 153, 156, 183, 186, 213, 216, 219, 222, 225, 253, 256, 259, 262, 265, 277, 280, 283, 286, 297, 300, 303, 306, 317, 320, 323, 326, 343, 346, 349, 352, 355, 369, 372, 375, 378, 381, 395, 398, 401, 404, 407, 437, 440, 443, 446, 449
B101 tests/ru/hse/client/TestServerlessAccountModuleData.py: 27, 30, 33, 57, 58, 61, 64, 67, 99, 102, 105, 121, 124, 127, 152, 153, 156, 188, 189, 192, 195, 198, 229, 232, 235, 250, 253, 256, 279, 280, 283, 286, 289, 321, 324, 327, 339
B101 tests/ru/hse/client/TestServerlessClientIntegrationAuth.py: 35, 36, 69, 99, 131, 161, 164, 167, 187, 190, 191, 217, 250, 253, 284, 287, 288
B101 tests/ru/hse/client/TestServerlessClientIntegrationData.py: 41, 76, 79, 123, 126, 153, 184, 221, 224, 260, 269, 306, 340, 349, 379, 382, 385, 417, 453, 488, 491, 526, 534, 571, 574, 608, 617
B105 tests/ru/hse/client/TestServerlessAccountManagerAuth.py: 20, 44, 87, 121, 164, 193, 232, 414
B105 tests/ru/hse/client/TestServerlessClientIntegrationAuth.py: 20, 51, 76, 106, 139, 174, 198, 229, 260
B105 tests/ru/hse/client/TestServerlessClientIntegrationData.py: 19, 46, 94, 133, 160, 191, 231, 284, 321, 356, 392, 424, 460, 498, 549, 589
B404 tests/ru/hse/client/TestRegression.py: 3
B404 tests/ru/hse/client/TestServerClientSystem.py: 3
B603 tests/ru/hse/client/TestServerClientSystem.py: 65
```

</details>

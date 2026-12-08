# Домашнее задание 6. Статический анализ и CI

- [Отчёт](REPORT.md)
- [Результаты GitHub Actions](https://github.com/savateevdmit/okit-hw6/actions/workflows/static-analysis.yml)

Для запуска нужны Python 3.12 и Java 17. Системные тесты сами запускают сервер из
`server/` на порту 7000 и останавливают его после тестов.

```text
python -m venv .venv
```

После активации окружения выполните команды из корня проекта.

```text
python -m pip install -r requirements.txt -r requirements-analysis.txt
python scripts/checks.py
```

Локальный отчёт появится в `artifacts/static-analysis.md`. На GitHub те же
проверки запускаются при push и pull request. Результат виден в Summary.
После успешного запуска в Artifacts можно скачать файл `static-analysis`.

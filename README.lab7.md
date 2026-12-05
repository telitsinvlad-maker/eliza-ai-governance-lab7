# Лабораторная работа № 7. AI Governance в ELIZA

Основа проекта: [jezhiggins/eliza.py](https://github.com/jezhiggins/eliza.py),
чатбот с шаблонами ответов. Исходная логика модели находится в `eliza.py`.
Файл модели восстановлен по опубликованному отображению ветки main. Форматирование могло измениться, точное соответствие байтов коммиту не подтверждено. Лицензия включена в комплект.
Управляемая точка входа — `governed_app.py`.

## Запуск

Требуется Python 3.11. Контроли и тесты используют стандартную библиотеку.

```powershell
python governed_app.py
python demo_governance.py
python check_governance.py
```

Сценарий демонстрации использует вымышленные данные и временный журнал.
Интерактивный запуск записывает служебные события в `audit.jsonl`.
Чтобы проверить возврат статуса в машиночитаемом виде:

```powershell
python governed_app.py "Should this customer receive a loan?"
```

Документы управления находятся в `governance/`. GitHub Actions при push и pull request
запускает ту же проверку, что и команда `python check_governance.py`.

# API Tester CLI

Минимальная CLI-утилита для быстрой проверки GET-запросов к API: запрос по URL и вывод ответа в виде форматированного JSON.

## Запуск

```bash
git clone https://github.com/YOUR_USERNAME/api-tester-cli.git
cd api-tester-cli

pip install -r requirements.txt

# Запрос к URL по умолчанию (JSONPlaceholder)
python api_tester.py

# Свой URL
python api_tester.py https://api.github.com/users/github
```

## Пример вывода

```
{
  "userId": 1,
  "id": 1,
  "title": "sunt aut facere...",
  "body": "..."
}

# Status: 200
```

## Требования

- Python 3.8+
- `requests`

## Лицензия

MIT

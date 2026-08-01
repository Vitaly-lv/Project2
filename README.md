# Telegram-бот: тип мышления

Telegram-бот на Python (aiogram 3.x), который определяет преобладающий тип мышления пользователя по результатам теста из 10 вопросов.

## Типы мышления

- analytical — аналитический
- humanitarian — гуманитарный
- creative — креативный
- practical — практический

## Требования

- Python 3.12+
- Telegram Bot Token
- Telegram ID менеджера для получения заявок на консультацию

## Установка и запуск

### Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Скопируйте `.env.example` в `.env` и заполните переменные:

```powershell
copy .env.example .env
```

Отредактируйте `.env`:

```env
BOT_TOKEN=ваш_токен_бота
MANAGER_ID=telegram_id_менеджера
CHANNEL_LINK=https://t.me/your_channel
CONSULTATION_URL=
```

Запуск бота:

```powershell
python main.py
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python main.py
```

## Переменные окружения

| Переменная | Описание |
|---|---|
| `BOT_TOKEN` | Токен Telegram-бота от [@BotFather](https://t.me/BotFather) |
| `MANAGER_ID` | Telegram ID менеджера для уведомлений о заявках |
| `CHANNEL_LINK` | Ссылка на Telegram-канал |
| `CONSULTATION_URL` | Внешняя ссылка на запись (если пустая — запись через бота) |

## Структура проекта

```
project/
├── main.py              # Точка входа, запуск long polling
├── config.py            # Загрузка настроек из .env
├── loader.py            # Инициализация Bot и Dispatcher
├── requirements.txt
├── README.md
├── .env
├── .env.example
├── .gitignore
├── data/
│   └── thinking_types_quiz.json
├── handlers/
│   ├── start.py         # Команда /start
│   ├── quiz.py          # Логика теста
│   ├── consultation.py  # FSM-запись на консультацию
│   └── common.py        # Fallback-обработчик
├── keyboards/
│   ├── menu.py          # Reply-клавиатура главного меню
│   └── quiz.py          # Inline-клавиатуры теста и результата
├── services/
│   ├── quiz_engine.py   # Загрузка вопросов и подсчёт баллов
│   └── results.py       # Описания типов и профессии
└── utils/
    └── states.py        # FSM-состояния
```

## Использование

1. Отправьте боту команду `/start`.
2. Нажмите **▶ Пройти тест**.
3. Прочитайте инструкцию и подтвердите начало теста.
4. Ответьте на 10 вопросов.
5. Получите результат с описанием типа мышления и подходящими профессиями.
6. Перейдите в канал или запишитесь на консультацию.

## Технологии

- Python 3.12
- aiogram 3.x
- asyncio
- long polling (без вебхуков)
- FSM (MemoryStorage)

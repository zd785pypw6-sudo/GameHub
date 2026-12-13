GAMEHUB — заготовка Telegram-бота и Mini App

ВАЖНО
Файл игры, который был загружен, содержит только фрагмент HTML/JavaScript
(до функции updateBadges). В нём отсутствуют CSS, элемент canvas в показанном
фрагменте, игровой цикл и функции отрисовки/обновления. Поэтому сейчас в
web/index.html стоит временная заглушка, а не сама игра.

ЧТО ВНУТРИ
- bot.py — Telegram-бот с кнопкой «ИГРАТЬ».
- web/index.html — временная страница Mini App.
- render.yaml и requirements.txt — настройки запуска бота на Render.

КАК РАЗВЕРНУТЬ С IPHONE
1. Создай репозиторий на GitHub и загрузи туда содержимое этой папки.
2. Размести папку web как статический сайт с HTTPS (например, через GitHub Pages).
   В настройках Pages выбери Deploy from a branch и папку /web, если интерфейс
   позволяет выбрать её. Получи публичный HTTPS-адрес.
3. На Render создай новый Background Worker из GitHub-репозитория.
   Build Command: pip install -r requirements.txt
   Start Command: python bot.py
4. В Environment Variables на Render добавь:
   BOT_TOKEN = токен, который выдал BotFather
   WEBAPP_URL = публичный HTTPS-адрес страницы игры
   Не публикуй токен в GitHub и не отправляй его в чат.
5. Запусти Worker. Открой своего бота в Telegram и отправь /start.
6. Нажми «ИГРАТЬ».

ПЕРЕД ПУБЛИЧНЫМ ЗАПУСКОМ
- Не добавляй BOT_TOKEN в исходники или публичный репозиторий.
- Если токен случайно оказался публичным, перевыпусти его через BotFather.
- Telegram Mini App должен открываться по HTTPS.

ЧТО НУЖНО ДЛЯ ВСТРАИВАНИЯ ИГРЫ
Пришли полный исходный файл игры (.html) либо все три файла HTML/CSS/JS.
Текущий файл игры заканчивается на updateBadges(), поэтому он не является
полной версией игры.

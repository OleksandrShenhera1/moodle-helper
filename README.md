# LNU Moodle Helper

<div align="center">

**Automate. Assist. Achieve.**

A browser extension and backend for LNU Moodle that helps you find answers to quiz questions directly on the page.

## Demo

![LNU Moodle Helper Demo](https://github.com/user-attachments/assets/94c0c469-3749-48f2-9ae5-5b33105b8a73)

[English](#english) · [Українська](#українська)

</div>

---

<a name="english"></a>

# 🇬🇧 English

## 📖 Navigation

- [About](#about)
- [Features](#features)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Installation](#installation)
  - [Clone Repository](#clone-repository)
  - [Extension Installation](#extension-installation)
  - [Extension with Remote Backend](#extension-with-remote-backend)
  - [Backend Installation](#backend-installation)
    - [Local Setup](#local-backend-setup)
    - [Hosting Setup](#backend-hosting-setup)
- [Backend Versions](#backend-versions)
- [Configuration](#configuration)

---

## About

**LNU Moodle Helper** is a browser extension designed to simplify working with tests on LNU Moodle.

Its main purpose is simple: complete a quiz, receive suggested answers, and make the process of achieving the maximum score easier.

The extension automatically reads the Moodle page, processes quiz questions, communicates with the backend, and displays the received answers directly below each question.

No manual copying, additional actions, or complicated configuration is required for the default local setup.

<!-- Add your SVG/GIF demonstration here -->
<!-- ![LNU Moodle Helper Demo](assets/demo.gif) -->

## Features

- **Private answers** — answers are displayed only in your browser and are not visible to other Moodle users.
- **Automatic page detection** — reads the current LNU Moodle quiz page without requiring manual input.
- **Automatic backend communication** — sends questions to your configured backend and receives the response.
- **Inline answers** — displays the received answer directly below the corresponding question.
- **Hover interaction** — answer fields react when you hover over them.
- **Flexible backend** — choose between running the backend locally or hosting it on your own server.

## How It Works

1. Open a quiz on LNU Moodle.
2. The extension automatically detects and reads the quiz questions.
3. The questions are sent to the configured backend.
4. The backend processes the request using Gemini.
5. The backend returns the response to the extension.
6. The extension displays the answer below the corresponding question.

## Project Structure

The project consists of two main components:

| Component | Description |
|---|---|
| `moodle-extension/` | Browser extension responsible for reading Moodle pages and displaying answers. |
| `backend/` | Python backend responsible for processing questions and communicating with Gemini. |
| `dist/` | Ready-to-use, built extension. |

## Installation

### Clone Repository

Clone the repository:

```bash
git clone <https://github.com/OleksandrShenhera1/moodle-helper.git>
cd moodle-helper
```

### Extension Installation

The repository already includes a built extension inside the `dist` directory.

1. Open Chrome and navigate to:

   `chrome://extensions/`

2. Enable **Developer mode** in the top-right corner.
3. Click **Load unpacked**.
4. Select the following directory:

   `moodle-helper/moodle-extension/dist`

5. The extension is now installed!

### Extension with Remote Backend

If you want to use a remotely hosted backend instead of running it locally, you need to change the backend URL in the extension.

1. Open:

   `moodle-extension/content.js`

2. Find the following request:

```javascript
fetch('http://localhost:8080/check'
```

3. Replace `http://localhost:8080` with your backend's URL.

For example:

```javascript
fetch('https://your-backend-domain.com/check'
```

4. Save the changes.
5. Open `chrome://extensions/`.
6. Reload the extension.

**Important:** Make sure your backend accepts requests from the extension's origin and that its CORS configuration allows them.

The extension is now configured to communicate with your remote backend.

### Backend Installation

There are two available backend implementations:

- `app.py`
- `apptest.py`

Both versions are supported. You can choose whichever suits your needs.

#### Local Backend Setup

**1. Navigate to the backend directory:**

```bash
cd backend
```

**2. Create a virtual environment:**

Windows:

```bash
python -m venv .venv
```

Linux / macOS:

```bash
python3 -m venv .venv
```

**3. Activate the virtual environment:**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

Linux / macOS:

```bash
source .venv/bin/activate
```

**4. Install dependencies:**

```bash
pip install -r requirements.txt
```

**5. Start the backend:**

Recommended:

```bash
python app.py
```

Alternatively:

```bash
python apptest.py
```

Your local backend is now running.

### Backend Hosting Setup

You can also host the backend on your own server.

1. Choose a hosting provider.
2. Clone the repository or upload the backend files to your server.
3. Follow the same Python environment and dependency installation steps described in [Local Backend Setup](#local-backend-setup).
4. Configure the required environment variables and Gemini API credentials.
5. Start the backend using `app.py` or `apptest.py`.
6. Make sure the server is accessible through your chosen URL.
7. Update the `fetch()` URL in `moodle-extension/content.js` as described in [Extension with Remote Backend](#extension-with-remote-backend).
8. Reload the extension in Chrome.

Your extension will now communicate with your hosted backend.

## Backend Versions

The project includes two backend implementations with different approaches to handling Gemini responses.

| Version | Description |
|---|---|
| `app.py` | Converts the response into JSON natively before sending it to the extension. |
| `apptest.py` | Instructs Gemini to return JSON-formatted responses directly. |

Both versions can be used.

**Recommendation:** I recommend `app.py`. It has been tested many times and has proven to be more stable in practice.

## Configuration

Before starting the backend, make sure your Gemini API credentials are configured correctly.

For remote deployments, also ensure that:

- Your backend is publicly accessible.
- The correct backend URL is configured in `content.js`.
- CORS allows requests from your extension.
- Your API credentials are kept private and are never committed to the repository.

---

<a name="українська"></a>

# 🇺🇦 Українська

## 📖 Навігація

- [Про проєкт](#про-проєкт)
- [Можливості](#можливості)
- [Як це працює](#як-це-працює)
- [Структура проєкту](#структура-проєкту)
- [Встановлення](#встановлення)
  - [Клонування репозиторію](#клонування-репозиторію)
  - [Встановлення розширення](#встановлення-розширення)
  - [Розширення з віддаленим Backend](#розширення-з-віддаленим-backend)
  - [Встановлення Backend](#встановлення-backend)
    - [Локальний запуск](#локальний-запуск-backend)
    - [Запуск на хостингу](#запуск-backend-на-хостингу)
- [Версії Backend](#версії-backend)
- [Налаштування](#налаштування)

---

## Про проєкт

**LNU Moodle Helper** — це браузерне розширення, створене для спрощення проходження тестів на платформі LNU Moodle.

Основна ідея проста: проходите тест, отримуєте запропоновані відповіді та спрощуєте процес досягнення максимального балу.

Розширення автоматично зчитує сторінку Moodle, обробляє питання, взаємодіє з Backend та відображає отримані відповіді безпосередньо під кожним питанням.

Для стандартного локального налаштування не потрібно вручну копіювати питання чи виконувати додаткові дії.

<!-- Тут можна додати SVG/GIF демонстрацію -->
<!-- ![Демонстрація LNU Moodle Helper](assets/demo.gif) -->

## Можливості

- **Приватність відповідей** — відповіді відображаються лише у вашому браузері та не видимі іншим користувачам Moodle.
- **Автоматичне зчитування сторінки** — розширення самостійно розпізнає поточну сторінку тесту LNU Moodle.
- **Автоматична взаємодія з Backend** — питання надсилаються на налаштований Backend, який повертає відповідь.
- **Відображення відповідей** — отримані відповіді з'являються безпосередньо під відповідними питаннями.
- **Інтерактивність при наведенні** — поля з відповідями реагують на наведення курсора.
- **Гнучкий Backend** — можна використовувати локальний сервер або власний хостинг.

## Як це працює

1. Відкриваєте тест на LNU Moodle.
2. Розширення автоматично зчитує питання зі сторінки.
3. Питання надсилаються на налаштований Backend.
4. Backend обробляє запит за допомогою Gemini.
5. Backend повертає відповідь розширенню.
6. Розширення відображає відповідь під відповідним питанням.

## Структура проєкту

Проєкт складається з двох основних компонентів:

| Компонент | Опис |
|---|---|
| `moodle-extension/` | Браузерне розширення, яке зчитує сторінки Moodle та відображає відповіді. |
| `backend/` | Python Backend, який обробляє питання та взаємодіє з Gemini. |
| `dist/` | Готова до встановлення зібрана версія розширення. |

## Встановлення

### Клонування репозиторію

Клонуйте репозиторій:

```bash
git clone <https://github.com/OleksandrShenhera1/moodle-helper.git>
cd moodle-helper
```

### Встановлення розширення

У репозиторії вже є готова зібрана версія розширення в директорії `dist`.

1. Відкрийте Chrome та перейдіть за адресою:

   `chrome://extensions/`

2. Увімкніть **Developer mode** у правому верхньому куті.
3. Натисніть **Load unpacked**.
4. Виберіть директорію:

   `moodle-helper/moodle-extension/dist`

5. Готово! Розширення встановлено.

### Розширення з віддаленим Backend

Якщо ви хочете використовувати Backend на віддаленому хостингу замість локального сервера, необхідно змінити адресу Backend у розширенні.

1. Відкрийте файл:

   `moodle-extension/content.js`

2. Знайдіть наступний запит:

```javascript
fetch('http://localhost:8080/check'
```

3. Замініть `http://localhost:8080` на адресу вашого Backend.

Наприклад:

```javascript
fetch('https://your-backend-domain.com/check'
```

4. Збережіть зміни.
5. Відкрийте `chrome://extensions/`.
6. Перезавантажте розширення.

**Важливо:** переконайтеся, що Backend приймає запити від вашого розширення, а його CORS-налаштування дозволяють такі запити.

Тепер розширення налаштоване для роботи з віддаленим Backend.

### Встановлення Backend

Проєкт містить дві реалізації Backend:

- `app.py`
- `apptest.py`

Обидві версії підтримуються. Ви можете використовувати будь-яку з них.

#### Локальний запуск Backend

**1. Перейдіть у директорію Backend:**

```bash
cd backend
```

**2. Створіть віртуальне середовище:**

Windows:

```bash
python -m venv .venv
```

Linux / macOS:

```bash
python3 -m venv .venv
```

**3. Активуйте віртуальне середовище:**

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

Linux / macOS:

```bash
source .venv/bin/activate
```

**4. Встановіть залежності:**

```bash
pip install -r requirements.txt
```

**5. Запустіть Backend:**

Рекомендований варіант:

```bash
python app.py
```

Альтернативний варіант:

```bash
python apptest.py
```

Готово! Локальний Backend запущено.

### Запуск Backend на хостингу

Також ви можете розмістити Backend на власному сервері.

1. Виберіть хостинг-провайдера.
2. Клонуйте репозиторій або завантажте файли Backend на сервер.
3. Повторіть кроки зі створення Python-середовища та встановлення залежностей, описані в розділі [Локальний запуск Backend](#локальний-запуск-backend).
4. Налаштуйте необхідні змінні середовища та Gemini API credentials.
5. Запустіть Backend за допомогою `app.py` або `apptest.py`.
6. Переконайтеся, що сервер доступний за вибраною вами адресою.
7. Змініть URL у `fetch()` у файлі `moodle-extension/content.js`, як описано в розділі [Розширення з віддаленим Backend](#розширення-з-віддаленим-backend).
8. Перезавантажте розширення в Chrome.

Тепер ваше розширення взаємодіятиме з Backend, розміщеним на хостингу.

## Версії Backend

Проєкт містить дві реалізації Backend, які відрізняються підходом до обробки відповідей Gemini.

| Версія | Опис |
|---|---|
| `app.py` | Самостійно перетворює отриману відповідь у JSON перед надсиланням розширенню. |
| `apptest.py` | Інструктує Gemini повертати відповіді безпосередньо у форматі JSON. |

Використовувати можна будь-яку версію.

**Рекомендація:** рекомендую `app.py`. Ця версія багаторазово тестувалася та показала себе стабільнішою на практиці.

## Налаштування

Перед запуском Backend переконайтеся, що ваші Gemini API credentials налаштовані правильно.

Для віддаленого розгортання також перевірте:

- Backend доступний через мережу.
- У `content.js` вказана правильна адреса Backend.
- CORS дозволяє запити від вашого розширення.
- API credentials залишаються приватними та не потрапляють у Git-репозиторій.

---

<div align="center">

**LNU Moodle Helper**

Made with ❤️ in Ukraine 🇺🇦

</div>

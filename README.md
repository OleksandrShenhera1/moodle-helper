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
    - [Gemini API Key Configuration](#gemini-api-key-configuration)
    - [Hosting Setup](#backend-hosting-setup)
- [Backend Versions](#backend-versions)
- [Configuration](#configuration)

---

## About

**LNU Moodle Helper** is a browser extension designed to simplify working with tests on LNU Moodle.

Its main purpose is simple: complete a quiz, receive suggested answers, and make the process of achieving the maximum score easier.

The extension automatically reads the Moodle page, processes quiz questions, communicates with the backend, and displays the received answers directly below each question.

No manual copying, additional actions, or complicated configuration is required for the default local setup.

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
git clone https://github.com/OleksandrShenhera1/moodle-helper.git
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

Linux / macOS (Bash / Zsh):

```bash
source .venv/bin/activate
```

Linux (Fish):

```fish
source .venv/bin/activate.fish
```

**4. Install dependencies:**

```bash
pip install -r requirements.txt
```

**5. Configure your Gemini API key:**

Follow the instructions in [Gemini API Key Configuration](#gemini-api-key-configuration).

**6. Start the backend:**

Recommended:

```bash
python app.py
```

Alternatively:

```bash
python apptest.py
```

Your local backend is now running.

#### Gemini API Key Configuration

Before running the backend, you need to provide your own **Gemini API key**.

**1. Get your API key**

1. Open [Google AI Studio](https://aistudio.google.com/apikey).
2. Sign in with your Google account.
3. Create an API key.
4. Copy the generated key.

**2. Set the environment variable**

The backend reads your API key from the `GEMINI_API_KEY_EXAM` environment variable:

```python
client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY_EXAM")
)
```

Choose your operating system and follow the instructions.

**Windows (PowerShell):**

```powershell
[Environment]::SetEnvironmentVariable(
    "GEMINI_API_KEY_EXAM",
    "your_gemini_api_key_here",
    "User"
)
```

Restart your terminal or IDE after setting the variable.

**Linux (Bash / Zsh):**

Add the following line to your `~/.bashrc` or `~/.zshrc`:

```bash
export GEMINI_API_KEY_EXAM="your_gemini_api_key_here"
```

Reload the configuration:

```bash
source ~/.bashrc
```

For Zsh, use `source ~/.zshrc` instead.

**Linux (Fish):**

```fish
set -Ux GEMINI_API_KEY_EXAM "your_gemini_api_key_here"
```

The `-Ux` flags make the variable available to future Fish sessions.

**3. Verify the configuration**

You can check whether the environment variable is available.

Windows (PowerShell):

```powershell
echo $env:GEMINI_API_KEY_EXAM
```

Linux (Bash / Zsh):

```bash
echo $GEMINI_API_KEY_EXAM
```

Linux (Fish):

```fish
echo $GEMINI_API_KEY_EXAM
```

If your key is displayed, the environment variable is configured.

**4. Alternative: Specify the API key directly in the code**

If you prefer, you can also insert your API key directly into the Gemini client initialization:

```python
client = genai.Client(
    api_key="your_gemini_api_key_here"
)
```

**Use this method at your own risk.** It is simpler, but your API key will be stored directly in the source code.

> **Security warning:** Never commit a file containing your real API key to a public GitHub repository or share it with other people. Anyone who gets access to your key may use your Gemini API quota.

#### Backend Hosting Setup

You can also host the backend on your own server.

1. Choose a hosting provider.
2. Clone the repository or upload the backend files to your server.
3. Follow the same Python environment and dependency installation steps described in [Local Backend Setup](#local-backend-setup).
4. Add `GEMINI_API_KEY_EXAM` to your hosting provider's environment variables or secrets settings. Use the same Gemini API key configuration described above.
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
- Your Gemini API key is configured as an environment variable on the server.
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
    - [Налаштування Gemini API Key](#налаштування-gemini-api-key)
    - [Запуск на хостингу](#запуск-backend-на-хостингу)
- [Версії Backend](#версії-backend)
- [Налаштування](#налаштування)

---

## Про проєкт

**LNU Moodle Helper** — це браузерне розширення, створене для спрощення проходження тестів на платформі LNU Moodle.

Основна ідея проста: проходите тест, отримуєте запропоновані відповіді та спрощуєте процес досягнення максимального балу.

Розширення автоматично зчитує сторінку Moodle, обробляє питання, взаємодіє з Backend та відображає отримані відповіді безпосередньо під кожним питанням.

Для стандартного локального налаштування не потрібно вручну копіювати питання чи виконувати додаткові дії.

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
git clone https://github.com/OleksandrShenhera1/moodle-helper.git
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

Linux / macOS (Bash / Zsh):

```bash
source .venv/bin/activate
```

Linux (Fish):

```fish
source .venv/bin/activate.fish
```

**4. Встановіть залежності:**

```bash
pip install -r requirements.txt
```

**5. Налаштуйте Gemini API Key:**

Виконайте інструкції з розділу [Налаштування Gemini API Key](#налаштування-gemini-api-key).

**6. Запустіть Backend:**

Рекомендований варіант:

```bash
python app.py
```

Альтернативний варіант:

```bash
python apptest.py
```

Готово! Локальний Backend запущено.

#### Налаштування Gemini API Key

Перед запуском Backend потрібно налаштувати власний **Gemini API key**.

**1. Отримання API-ключа**

1. Перейдіть на [Google AI Studio](https://aistudio.google.com/apikey).
2. Увійдіть у свій Google-акаунт.
3. Створіть API key.
4. Скопіюйте згенерований ключ.

**2. Додавання змінної середовища**

Backend отримує API-ключ зі змінної середовища `GEMINI_API_KEY_EXAM`:

```python
client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY_EXAM")
)
```

Виберіть свою операційну систему та виконайте відповідні інструкції.

**Windows (PowerShell):**

```powershell
[Environment]::SetEnvironmentVariable(
    "GEMINI_API_KEY_EXAM",
    "your_gemini_api_key_here",
    "User"
)
```

Після додавання змінної перезапустіть термінал або IDE.

**Linux (Bash / Zsh):**

Додайте наступний рядок у файл `~/.bashrc` або `~/.zshrc`:

```bash
export GEMINI_API_KEY_EXAM="your_gemini_api_key_here"
```

Перезавантажте конфігурацію:

```bash
source ~/.bashrc
```

Для Zsh використовуйте `source ~/.zshrc`.

**Linux (Fish):**

```fish
set -Ux GEMINI_API_KEY_EXAM "your_gemini_api_key_here"
```

Прапорці `-Ux` дозволяють зберегти змінну та використовувати її в наступних сесіях Fish.

**3. Перевірка налаштування**

Переконайтеся, що змінна середовища доступна.

Windows (PowerShell):

```powershell
echo $env:GEMINI_API_KEY_EXAM
```

Linux (Bash / Zsh):

```bash
echo $GEMINI_API_KEY_EXAM
```

Linux (Fish):

```fish
echo $GEMINI_API_KEY_EXAM
```

Якщо ключ відображається, змінну середовища налаштовано.

**4. Альтернативний спосіб: вказати API-ключ безпосередньо в коді**

За бажанням можна вставити API-ключ прямо під час створення Gemini Client:

```python
client = genai.Client(
    api_key="your_gemini_api_key_here"
)
```

**Використовуйте цей спосіб на власний ризик.** Він простіший, але API-ключ зберігатиметься безпосередньо у вихідному коді.

> **Попередження щодо безпеки:** ніколи не публікуйте файл із реальним API-ключем у відкритому GitHub-репозиторії та не передавайте його іншим людям. Будь-хто, хто отримає доступ до ключа, зможе використовувати вашу квоту Gemini API.

#### Запуск Backend на хостингу

Також ви можете розмістити Backend на власному сервері.

1. Виберіть хостинг-провайдера.
2. Клонуйте репозиторій або завантажте файли Backend на сервер.
3. Повторіть кроки зі створення Python-середовища та встановлення залежностей, описані в розділі [Локальний запуск Backend](#локальний-запуск-backend).
4. Додайте `GEMINI_API_KEY_EXAM` у налаштування змінних середовища або Secrets вашого хостинг-провайдера. Використовуйте той самий ключ Gemini, який описаний вище.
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

Перед запуском Backend переконайтеся, що ваш Gemini API key налаштований правильно.

Для віддаленого розгортання також перевірте:

- Backend доступний через мережу.
- У `content.js` вказана правильна адреса Backend.
- CORS дозволяє запити від вашого розширення.
- Gemini API key налаштований як змінна середовища на сервері.
- API-ключ залишається приватним і не потрапляє до Git-репозиторію.

---

<div align="center">

**LNU Moodle Helper**

</div>

# 📚 Bookscrape Price Tracker & Telegram Alert Bot

A Python-based automated web scraper that tracks book listings from target websites, saves data into an SQLite database to avoid duplicates, and sends instant alert notifications via a Telegram Bot.

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)

## ✨ Features

- **Automated Web Scraping:** Extracts book title, price, and star ratings using BeautifulSoup.
- **Smart Duplicate Filtering:** Integrates SQLite database to store existing records and prevent spam alerts.
- **Instant Telegram Alerts:** Sends structured Markdown notifications directly to your Telegram chat.
- **Encoding Safe:** Built-in handling for special currency symbols (UTF-8).

## 🛠️ Tech Stack

- **Language:** Python 3.14
- **Scraping:** BeautifulSoup4, Requests
- **Database:** SQLite3
- **Bot:** Telegram Bot API
- **Environment Management:** python-dotenv

## 🚀 Quick Start

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/hafizardiansaputra09-design/python_bot_automation.git](https://github.com/hafizardiansaputra09-design/python_bot_automation.git)
   cd python_bot_automation

2. **Set up Virtual Environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate

3. **Install dependencies:**
    ```bash
   pip install -r requirements.txt

4. **Configure Environment Variables:**
   Create a .env file in the root directory:
   ```env
   TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
   TELEGRAM_CHAT_ID=your_chat_id_here

5. **Run the script:**
   ```bash
   python3 main.py

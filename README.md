# Telegram Bot (Ready-to-use)

## What it does
- Replies to `/start`
- Echoes any text message you send

## Local run (optional)
1) Install Python 3.11+
2) Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3) Set your bot token:
   ```bash
   export BOT_TOKEN="YOUR_TOKEN_FROM_BOTFATHER"
   ```
4) Run:
   ```bash
   python bot.py
   ```

## Deploy (Render quick steps)
1) Push these files to a GitHub repo
2) Render -> New + -> Web Service -> select repo
3) Build Command:
   ```bash
   pip install -r requirements.txt
   ```
4) Start Command:
   ```bash
   python bot.py
   ```
5) Add Environment Variable:
   - Key: `BOT_TOKEN`
   - Value: your BotFather token

# 🤖 solazetech Portfolio Bot

A Telegram bot that serves as my interactive developer portfolio.
Built with Python and aiogram — because the best way to prove you can build bots is to build one.

## What it does

- Shows all my projects with descriptions and links
- Lists every service I offer with full details
- Displays client testimonials
- Has a full lead capture flow (hire me form) that notifies me instantly
- Runs 24/7 on Railway

## Bot flow

```
/start
├── My Projects       → 4 project cards with details + GitHub/demo links
├── What I Build      → 5 service categories with full descriptions
├── About Ezekiel     → Bio, stack, contact links
├── Testimonials      → Client quotes + hire CTA
└── Hire Me           → 3-step lead form → notifies me on Telegram
```

## Stack

- Python 3.11+
- aiogram 3.7
- Railway (hosting)

## Deploy your own

1. Clone this repo
2. Create a bot via [@BotFather](https://t.me/BotFather) and copy the token
3. Copy `.env.example` to `.env` and fill in your values
4. Install dependencies: `pip install -r requirements.txt`
5. Run: `python bot.py`

## Deploy to Railway (free, 24/7)

1. Push this repo to GitHub
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Add your environment variables in Railway's dashboard
4. Done — it runs forever

## Environment variables

| Variable | Description |
|---|---|
| `BOT_TOKEN` | Your bot token from @BotFather |
| `EZEKIEL_TELEGRAM` | Your Telegram username (without @) |
| `NOTIFY_CHAT_ID` | Your chat ID for lead notifications |

---

Built by [Ezekiel](https://t.me/solaze_tech) · [@solazetech](https://x.com/solazetech)

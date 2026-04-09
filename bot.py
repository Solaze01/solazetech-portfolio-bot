import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message, CallbackQuery,
    InlineKeyboardMarkup, InlineKeyboardButton
)
from aiogram.filters import CommandStart, Command
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Strip quotes and whitespace from env vars — fixes common .env formatting issues
BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip().strip('"').strip("'")
EZEKIEL_TELEGRAM = os.getenv("EZEKIEL_TELEGRAM", "solaze_tech").strip()
EZEKIEL_TELEGRAM_MD = EZEKIEL_TELEGRAM.replace("_", "\\_")
NOTIFY_CHAT_ID = os.getenv("NOTIFY_CHAT_ID", "").strip().strip('"').strip("'")

logger.info(f"✅ Bot starting — NOTIFY_CHAT_ID loaded as: '{NOTIFY_CHAT_ID}'")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())


async def send_notification(text: str):
    """Send notification to Ezekiel. Logs full error if it fails."""
    if not NOTIFY_CHAT_ID:
        logger.error("❌ NOTIFY_CHAT_ID is empty — check your .env file")
        return
    try:
        await bot.send_message(chat_id=int(NOTIFY_CHAT_ID), text=text)
        logger.info("✅ Notification sent successfully")
    except Exception as e:
        logger.error(f"❌ Notification FAILED: {type(e).__name__}: {e}")


# ── FSM States ─────────────────────────────────────────────
class HireFlow(StatesGroup):
    bot_type = State()
    goal = State()
    budget = State()
    contact = State()


# ── Keyboards ───────────────────────────────────────────────
def main_menu_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🤖 My Projects", callback_data="projects"),
            InlineKeyboardButton(text="⚙️ What I Build", callback_data="services"),
        ],
        [
            InlineKeyboardButton(text="👤 About Ezekiel", callback_data="about"),
            InlineKeyboardButton(text="💬 Testimonials", callback_data="testimonials"),
        ],
        [
            InlineKeyboardButton(text="🚀 Hire Me", callback_data="hire_start"),
        ]
    ])


def back_kb(back_to="main"):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="← Back to menu", callback_data=f"back_{back_to}")]
    ])


def projects_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Telegram Marketplace", callback_data="proj_ecommerce")],
        [InlineKeyboardButton(text="🧠 NeuroBot AI Assistant", callback_data="proj_neuro")],
        [InlineKeyboardButton(text="🏢 BotNexus Enterprise", callback_data="proj_enterprise")],
        [InlineKeyboardButton(text="📚 SOLAZE — Campus Bot", callback_data="proj_solaze")],
        [InlineKeyboardButton(text="← Back to menu", callback_data="back_main")],
    ])


def services_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⚡ Automation bots", callback_data="svc_automation")],
        [InlineKeyboardButton(text="💳 Payment bots", callback_data="svc_payment")],
        [InlineKeyboardButton(text="📈 Crypto & trading bots", callback_data="svc_crypto")],
        [InlineKeyboardButton(text="👥 Community bots", callback_data="svc_community")],
        [InlineKeyboardButton(text="🤖 AI-powered bots", callback_data="svc_ai")],
        [InlineKeyboardButton(text="← Back to menu", callback_data="back_main")],
    ])


def hire_bottype_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⚡ Automation", callback_data="ht_automation"),
         InlineKeyboardButton(text="💳 Payments", callback_data="ht_payment")],
        [InlineKeyboardButton(text="📈 Crypto", callback_data="ht_crypto"),
         InlineKeyboardButton(text="👥 Community", callback_data="ht_community")],
        [InlineKeyboardButton(text="🤖 AI Bot", callback_data="ht_ai"),
         InlineKeyboardButton(text="🔧 Custom", callback_data="ht_custom")],
    ])


def hire_budget_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Under $100", callback_data="hb_under100")],
        [InlineKeyboardButton(text="$100 – $300", callback_data="hb_100_300")],
        [InlineKeyboardButton(text="$300 – $500", callback_data="hb_300_500")],
        [InlineKeyboardButton(text="$500+", callback_data="hb_500plus")],
        [InlineKeyboardButton(text="Let's discuss", callback_data="hb_discuss")],
    ])


# ── Content ─────────────────────────────────────────────────
PROJECTS = {
    "proj_ecommerce": {
        "title": "🛒 Telegram Marketplace Bot",
        "body": (
            "A full location-based marketplace built entirely inside Telegram.\n\n"
            "🔹 Buyers discover nearby sellers, browse products, pay with crypto\n"
            "🔹 Sellers manage their store, stock, earnings & delivery proof\n"
            "🔹 P2P crypto trading between users (BTC, TON, USDT)\n"
            "🔹 CryptoPay integration for secure in-chat payments\n"
            "🔹 Admin dashboard with commission & payout tracking\n\n"
            "🛠 Stack: Python · aiogram · PostgreSQL · CryptoPay API\n\n"
            "📺 Demo: https://youtube.com (client work — video available)\n"
            "💻 Code: github.com/Solaze01/Telegram-E-Commerce-Platform"
        ),
    },
    "proj_neuro": {
        "title": "🧠 NeuroBot — AI Assistant",
        "body": (
            "An intelligent multimodal Telegram assistant powered by GPT-4.\n\n"
            "🔹 Text, voice, and image understanding in one bot\n"
            "🔹 Context-aware conversations with memory\n"
            "🔹 Custom persona and system prompt configuration\n"
            "🔹 Deployable for businesses as a smart support agent\n\n"
            "🛠 Stack: Python · aiogram · OpenAI GPT-4 · Redis\n\n"
            "💻 Code: github.com/Solaze01/NeuroBot-AI"
        ),
    },
    "proj_enterprise": {
        "title": "🏢 BotNexus — Enterprise Automation",
        "body": (
            "Enterprise-grade automation bot for teams and businesses.\n\n"
            "🔹 Automated scheduling, alerts & workflow triggers\n"
            "🔹 Role-based access for team members\n"
            "🔹 Integration with external APIs and webhooks\n"
            "🔹 Reporting and analytics delivered to Telegram\n\n"
            "🛠 Stack: Python · aiogram · PostgreSQL · REST APIs\n\n"
            "💻 Code: github.com/Solaze01/botnexus-enterprise"
        ),
    },
    "proj_solaze": {
        "title": "📚 SOLAZE — Campus Anonymous Bot",
        "body": (
            "A safe space for students on campus to share stories anonymously.\n\n"
            "🔹 Fully anonymous story submission — no identity revealed\n"
            "🔹 Human advisors connected inside Telegram to assist students\n"
            "🔹 Moderation system to keep the space safe\n"
            "🔹 Built with student mental health and community in mind\n\n"
            "🛠 Stack: Python · aiogram · PostgreSQL\n\n"
            "🚀 Coming soon — launching on campus shortly"
        ),
    },
}

SERVICES = {
    "svc_automation": {
        "title": "⚡ Automation Bots",
        "body": (
            "I automate repetitive workflows so your team can focus on what matters.\n\n"
            "✅ Scheduled messages & announcements\n"
            "✅ Auto-responses and smart triggers\n"
            "✅ Webhook integrations with any external tool\n"
            "✅ Report generation delivered to Telegram\n"
            "✅ Multi-step workflow automation\n\n"
            "Perfect for: businesses, agencies, content creators"
        ),
    },
    "svc_payment": {
        "title": "💳 Payment Bots",
        "body": (
            "Accept payments directly inside Telegram — no redirects, no friction.\n\n"
            "✅ Stripe integration for card payments\n"
            "✅ CryptoPay for BTC, TON, USDT, ETH\n"
            "✅ Order management & confirmation flow\n"
            "✅ Invoice generation and receipts\n"
            "✅ Subscription and recurring billing support\n\n"
            "Perfect for: e-commerce stores, digital products, services"
        ),
    },
    "svc_crypto": {
        "title": "📈 Crypto & Trading Bots",
        "body": (
            "Real-time crypto tools and trading automation inside Telegram.\n\n"
            "✅ Price alerts for any token/pair\n"
            "✅ Binance & exchange API integrations\n"
            "✅ P2P trading flows between users\n"
            "✅ Portfolio tracking and notifications\n"
            "✅ Signal bots for trading communities\n\n"
            "Perfect for: traders, crypto communities, DeFi projects"
        ),
    },
    "svc_community": {
        "title": "👥 Community Management Bots",
        "body": (
            "Keep your Telegram groups active, safe, and well-managed.\n\n"
            "✅ Auto-moderation (spam, links, keywords)\n"
            "✅ Welcome messages & onboarding flows\n"
            "✅ Verification gates before joining\n"
            "✅ Polls, leaderboards, engagement tools\n"
            "✅ Admin commands and role management\n\n"
            "Perfect for: communities, DAOs, membership groups"
        ),
    },
    "svc_ai": {
        "title": "🤖 AI-Powered Bots",
        "body": (
            "Bring GPT-4 intelligence into your Telegram workflow.\n\n"
            "✅ Custom AI assistant with your persona/brand\n"
            "✅ Customer support automation\n"
            "✅ Document analysis and Q&A\n"
            "✅ Voice message transcription + reply\n"
            "✅ Image understanding and description\n\n"
            "Perfect for: businesses, educators, content platforms"
        ),
    },
}

TESTIMONIALS = [
    {
        "quote": "Ezekiel built exactly what I described and delivered faster than expected. The marketplace bot handles real payments and our users love it.",
        "author": "— Client, Telegram Marketplace project",
    },
]

ABOUT_TEXT = (
    "👤 *About Ezekiel*\n\n"
    "I'm a full-service Telegram bot developer based in Nigeria, "
    "building bots that actually work for real people.\n\n"
    "From crypto alerts and payment automation to community management "
    "and campus tools — I use Python to turn real problems into bots "
    "people rely on daily.\n\n"
    "I go by *solazetech*, and I build with one goal: "
    "your bot should feel like it was made exactly for you.\n\n"
    "🛠 *Stack:* Python · aiogram · PostgreSQL · Redis · OpenAI · Stripe · CryptoPay\n\n"
    "🔗 GitHub: github.com/Solaze01\n"
    "🐦 Twitter: @solazetech\n"
    f"📬 Telegram: @{EZEKIEL_TELEGRAM}"
)


# ── Handlers ─────────────────────────────────────────────────
@dp.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    first = message.from_user.first_name or "there"
    text = (
        f"Hey {first}! 👋\n\n"
        "I'm *Ezekiel* — Telegram bot developer.\n"
        "I build bots for e-commerce, crypto, automation, AI, and communities.\n\n"
        "This bot is my portfolio — explore my work, see what I build, "
        "or get in touch to start a project. 🚀"
    )
    await message.answer(text, parse_mode="Markdown", reply_markup=main_menu_kb())


@dp.message(Command("menu"))
async def cmd_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Here's the main menu 👇", reply_markup=main_menu_kb())


@dp.message(Command("test"))
async def cmd_test(message: Message):
    """Hidden command — lets Ezekiel verify notifications are working."""
    await message.answer("🔔 Sending test notification to your account...")
    await send_notification(
        "✅ TEST — Notifications are working!\n\n"
        f"Triggered by: @{message.from_user.username or 'you'}\n"
        f"NOTIFY_CHAT_ID in use: {NOTIFY_CHAT_ID}"
    )
    await message.answer("Done. Check if you received the notification on your main account.")


# Back to main menu
@dp.callback_query(F.data == "back_main")
async def back_main(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.edit_text(
        "Main menu — choose what you'd like to explore 👇",
        reply_markup=main_menu_kb()
    )


# ── Projects ─────────────────────────────────────────────────
@dp.callback_query(F.data == "projects")
async def show_projects(callback: CallbackQuery):
    await callback.message.edit_text(
        "🤖 *My Projects*\n\nHere's what I've built — tap any project to see the details:",
        parse_mode="Markdown",
        reply_markup=projects_kb()
    )


@dp.callback_query(F.data.startswith("proj_"))
async def show_project(callback: CallbackQuery):
    project = PROJECTS.get(callback.data)
    if not project:
        await callback.answer("Project not found.")
        return
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="← Back to projects", callback_data="projects")],
        [InlineKeyboardButton(text="🚀 Hire Me for something like this", callback_data="hire_start")],
    ])
    await callback.message.edit_text(
        f"*{project['title']}*\n\n{project['body']}",
        parse_mode="Markdown",
        reply_markup=kb
    )


# ── Services ─────────────────────────────────────────────────
@dp.callback_query(F.data == "services")
async def show_services(callback: CallbackQuery):
    await callback.message.edit_text(
        "⚙️ *What I Build*\n\nTap a service to see what's included:",
        parse_mode="Markdown",
        reply_markup=services_kb()
    )


@dp.callback_query(F.data.startswith("svc_"))
async def show_service(callback: CallbackQuery):
    service = SERVICES.get(callback.data)
    if not service:
        await callback.answer("Service not found.")
        return
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="← Back to services", callback_data="services")],
        [InlineKeyboardButton(text="🚀 Get a quote", callback_data="hire_start")],
    ])
    await callback.message.edit_text(
        f"*{service['title']}*\n\n{service['body']}",
        parse_mode="Markdown",
        reply_markup=kb
    )


# ── About ─────────────────────────────────────────────────────
@dp.callback_query(F.data == "about")
async def show_about(callback: CallbackQuery):
    await callback.message.edit_text(
        ABOUT_TEXT,
        parse_mode="Markdown",
        reply_markup=back_kb()
    )


# ── Testimonials ──────────────────────────────────────────────
@dp.callback_query(F.data == "testimonials")
async def show_testimonials(callback: CallbackQuery):
    text = "💬 *What clients say*\n\n"
    for t in TESTIMONIALS:
        text += f'_{t["quote"]}_\n{t["author"]}\n\n'
    text += "Ready to be the next success story? 👇"
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Hire Me", callback_data="hire_start")],
        [InlineKeyboardButton(text="← Back to menu", callback_data="back_main")],
    ])
    await callback.message.edit_text(text, parse_mode="Markdown", reply_markup=kb)


# ── Hire Me Flow ──────────────────────────────────────────────
@dp.callback_query(F.data == "hire_start")
async def hire_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state(HireFlow.bot_type)
    await callback.message.edit_text(
        "🚀 *Let's build something together!*\n\n"
        "Just 3 quick questions and I'll get back to you fast.\n\n"
        "*Step 1 of 3* — What type of bot do you need?",
        parse_mode="Markdown",
        reply_markup=hire_bottype_kb()
    )


@dp.callback_query(HireFlow.bot_type, F.data.startswith("ht_"))
async def hire_bot_type(callback: CallbackQuery, state: FSMContext):
    labels = {
        "ht_automation": "Automation bot",
        "ht_payment": "Payment bot",
        "ht_crypto": "Crypto/trading bot",
        "ht_community": "Community bot",
        "ht_ai": "AI-powered bot",
        "ht_custom": "Custom project",
    }
    chosen = labels.get(callback.data, callback.data)
    await state.update_data(bot_type=chosen)
    await state.set_state(HireFlow.goal)
    await callback.message.edit_text(
        f"✅ Got it — *{chosen}*\n\n"
        "*Step 2 of 3* — Briefly describe what your bot should do.\n\n"
        "Just type it in 1–3 sentences:",
        parse_mode="Markdown"
    )


@dp.message(HireFlow.goal)
async def hire_goal(message: Message, state: FSMContext):
    await state.update_data(goal=message.text)
    await state.set_state(HireFlow.budget)
    await message.answer(
        "*Step 3 of 3* — What's your budget range?",
        parse_mode="Markdown",
        reply_markup=hire_budget_kb()
    )


@dp.callback_query(HireFlow.budget, F.data.startswith("hb_"))
async def hire_budget(callback: CallbackQuery, state: FSMContext):
    labels = {
        "hb_under100": "Under $100",
        "hb_100_300": "$100 – $300",
        "hb_300_500": "$300 – $500",
        "hb_500plus": "$500+",
        "hb_discuss": "Open to discuss",
    }
    chosen = labels.get(callback.data, callback.data)
    await state.update_data(budget=chosen)
    await state.set_state(HireFlow.contact)
    await callback.message.edit_text(
        f"✅ Budget: *{chosen}*\n\n"
        "Last step — just send me your *@username* or email so I can reach you.\n\n"
        "_(Your Telegram username is the fastest way)_",
        parse_mode="Markdown"
    )


@dp.message(HireFlow.contact)
async def hire_contact(message: Message, state: FSMContext):
    data = await state.get_data()
    await state.clear()

    summary = (
        "🔔 New lead from portfolio bot!\n\n"
        f"👤 Name: {message.from_user.full_name}\n"
        f"🆔 Telegram: @{message.from_user.username or 'no username'}\n"
        f"🤖 Bot type: {data.get('bot_type', 'N/A')}\n"
        f"🎯 Goal: {data.get('goal', 'N/A')}\n"
        f"💰 Budget: {data.get('budget', 'N/A')}\n"
        f"📬 Contact given: {message.text}"
    )

    await send_notification(summary)

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="← Back to menu", callback_data="back_main")],
    ])
    await message.answer(
        "🎉 *All done!*\n\n"
        "I've received your request and I'll get back to you within 24 hours.\n\n"
        f"You can also reach me directly on Telegram: @{EZEKIEL_TELEGRAM_MD}\n\n"
        "_Thanks for reaching out — let's build something great!_ 🚀",
        parse_mode="Markdown",
        reply_markup=kb
    )


# ── Fallback ──────────────────────────────────────────────────
@dp.message()
async def fallback(message: Message, state: FSMContext):
    current = await state.get_state()
    if current:
        return
    await message.answer(
        "Use the menu to explore my work 👇",
        reply_markup=main_menu_kb()
    )


# ── Main ──────────────────────────────────────────────────────
async def main():
    logger.info("Starting solazetech portfolio bot...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
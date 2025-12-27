import telebot
import time
import json
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

# ======================
# 🔐 CONFIG (EDIT ONLY THIS)
# ======================
TOKEN = "7816401651:AAF9xWvCVLHDtTKitP28EKCnO8QFjlDIicw"
ADMIN_ID = 7348698420   # @userinfobot se lo
FORCE_CHANNEL = "@DAYS2GO"  # @ ke saath
USERS_FILE = "users.json"
DAILY_FILE = "daily.json"

bot = telebot.TeleBot(TOKEN, parse_mode="Markdown")

# ======================
# 📦 APK DATABASE (EDIT LINKS HERE)
# ======================
APKS = {
    "🟨 CAPCUT PRO": ("CAPCUT PRO", "https://t.me/days2go/53"),
    "🟨 KINEMASTER PRO": ("KINEMASTER PRO", "https://t.me/days2go/46"),
    "🟨 FILMORA PRO": ("FILMORA PRO", "https://t.me/days2go/23"),
    "🟨 SCREEN RECORDER": ("SCREEN RECORDER PRO", "https://t.me/days2go/54"),
    "🟨 APP CLONER": ("APP CLONER", "https://t.me/days2go/47"),
    "🏆 FF TOURNAMENT": ("FF TOURNAMENT APK", "https://t.me/days2go/59")
}

# ======================
# 📂 STORAGE
# ======================
def load(file):
    try:
        with open(file) as f:
            return set(json.load(f))
    except:
        return set()

def save(file, data):
    with open(file, "w") as f:
        json.dump(list(data), f)

users = load(USERS_FILE)
daily = load(DAILY_FILE)

# ======================
# 🔒 FORCE JOIN CHECK
# ======================
def is_joined(uid):
    try:
        status = bot.get_chat_member(FORCE_CHANNEL, uid).status
        return status in ["member", "administrator", "creator"]
    except:
        return False

# ======================
# 🟡 MENUS
# ======================
def main_menu():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    for k in APKS:
        kb.add(KeyboardButton(k))
    kb.add(
        KeyboardButton("🔍 SEARCH APK"),
        KeyboardButton("📊 BOT STATS")
    )
    return kb

def back_menu():
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("🏠 MAIN MENU"))
    return kb

# ======================
# ▶️ START
# ======================
@bot.message_handler(commands=["start"])
def start(m):
    if not is_joined(m.chat.id):
        bot.send_message(
            m.chat.id,
            f"🔒 *Join channel first*\n\n👉 {FORCE_CHANNEL}\n\nThen send /start again"
        )
        return

    users.add(m.chat.id)
    daily.add(m.chat.id)
    save(USERS_FILE, users)
    save(DAILY_FILE, daily)

    bot.send_message(
        m.chat.id,
        "🟡━━━━━━━━━━━━━━━━🟡\n"
        "💛 *DAYS2GO BOT* 💛\n"
        "🟡━━━━━━━━━━━━━━━━🟡\n\n"
        "🔥 *Premium MOD Apps – FREE* 🔥\n"
        "👇 Choose an option 👇",
        reply_markup=main_menu()
    )

# ======================
# 🏠 MENU
# ======================
@bot.message_handler(func=lambda m: m.text == "🏠 MAIN MENU")
def menu(m):
    start(m)

# ======================
# 📥 APK DOWNLOAD
# ======================
@bot.message_handler(func=lambda m: m.text in APKS)
def apk(m):
    name, link = APKS[m.text]
    msg = bot.send_message(
        m.chat.id,
        f"🟡 *{name}*\n\n"
        f"⬇️ *Direct Download:*\n{link}\n\n"
        "🧼 _Auto delete in 30 sec_",
        reply_markup=back_menu()
    )
    time.sleep(30)
    try:
        bot.delete_message(m.chat.id, msg.message_id)
    except:
        pass

# ======================
# 🔍 SEARCH
# ======================
@bot.message_handler(func=lambda m: m.text == "🔍 SEARCH APK")
def search(m):
    bot.send_message(
        m.chat.id,
        "🔍 *Send app name*\n\nExample:\n`capcut`",
        reply_markup=back_menu()
    )
    bot.register_next_step_handler(m, do_search)

def do_search(m):
    q = m.text.lower()
    found = False
    for k, v in APKS.items():
        if q in v[0].lower():
            bot.send_message(
                m.chat.id,
                f"🟡 *{v[0]}*\n{v[1]}",
                reply_markup=back_menu()
            )
            found = True
    if not found:
        bot.send_message(m.chat.id, "❌ No APK found", reply_markup=back_menu())

# ======================
# 📊 STATS
# ======================
@bot.message_handler(func=lambda m: m.text == "📊 BOT STATS")
def stats_btn(m):
    bot.send_message(
        m.chat.id,
        f"📊 *BOT STATS*\n\n"
        f"👥 Total Users: {len(users)}\n"
        f"📆 Today Users: {len(daily)}",
        reply_markup=back_menu()
    )

# ======================
# 🛠 ADMIN COMMANDS
# ======================
@bot.message_handler(commands=["admin"])
def admin(m):
    if m.chat.id == ADMIN_ID:
        bot.send_message(
            m.chat.id,
            "🛠 *ADMIN PANEL*\n\n"
            "/stats\n"
            "/broadcast Your message"
        )

@bot.message_handler(commands=["stats"])
def admin_stats(m):
    if m.chat.id == ADMIN_ID:
        bot.send_message(
            m.chat.id,
            f"👑 *ADMIN STATS*\n\n"
            f"👥 Total Users: {len(users)}\n"
            f"📆 Today Users: {len(daily)}"
        )

@bot.message_handler(commands=["broadcast"])
def broadcast(m):
    if m.chat.id != ADMIN_ID:
        return
    msg = m.text.replace("/broadcast", "").strip()
    sent = 0
    for u in users:
        try:
            bot.send_message(u, f"📢 *Broadcast*\n\n{msg}")
            sent += 1
            time.sleep(0.05)
        except:
            pass
    bot.send_message(m.chat.id, f"✅ Sent to {sent} users")

# ======================
# 🚀 RUN (RENDER SAFE)
# ======================
print("🤖 FINAL SUPER DUPER BOT RUNNING")
bot.infinity_polling()
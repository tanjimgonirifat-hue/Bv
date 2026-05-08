import telebot
import pyotp
import requests
import random
import time
import os
import threading
from flask import Flask
from faker import Faker
from concurrent.futures import ThreadPoolExecutor

# --- ⚙️ কনফিগারেশন (Configuration) ---
TOKEN = '8783194900:AAH__MsqIgqwKn_-Pzg2NdxQsIJ1OjvAVY8' 
WEB_APP_URL = "https://script.google.com/macros/s/AKfycbwsevBN0x4ApVe17lnwiIZEpUE9kS6HkNrKMxSZKx10l6J4ng5wpS7FRVyODOQVPS-uJw/exec"
ADMIN_ID = 8061525743 
BOT_NAME = "𝐓𝐚𝐧𝐣𝐢𝐦 𝐀𝐮𝐭𝐨𝐦𝐚𝐭𝐢𝐨𝐧"

bot = telebot.TeleBot(TOKEN, threaded=True, num_threads=30)
app = Flask(__name__)
fake = Faker()
executor = ThreadPoolExecutor(max_workers=20)

# ডাটা স্টোরেজ
user_tasks = {}

@app.route('/')
def home():
    return f"🚀 {BOT_NAME} System is Flying High!"

# --- 📥 গুগল শিটে ডাটা পাঠানোর ফাস্ট ফাংশন ---
def send_to_sheet(row):
    try:
        requests.post(WEB_APP_URL, json={"row": row}, headers={"Content-Type": "application/json"}, timeout=15)
    except:
        pass

# --- 🎨 স্টাইলিশ মেইন মেনু ---
def main_menu(user_id):
    markup = telebot.types.ReplyKeyboardMarkup(row_width=3, resize_keyboard=True)
    markup.add(telebot.types.KeyboardButton('🚀 𝐒𝐭𝐚𝐫𝐭 𝐖𝐨𝐫𝐤'))
    markup.add(
        telebot.types.KeyboardButton('👤 𝐌𝐲 𝐏𝐫𝐨𝐟𝐢𝐥𝐞'), 
        telebot.types.KeyboardButton('💸 𝐖𝐢𝐭𝐡𝐝𝐫𝐚𝐰'), 
        telebot.types.KeyboardButton('👥 𝐑𝐞𝐟𝐞𝐫𝐫𝐚𝐥')
    )
    markup.add(telebot.types.KeyboardButton('🏆 𝐓𝐨𝐩 𝐖𝐨𝐫𝐤𝐞𝐫𝐬'), telebot.types.KeyboardButton('📞 𝐒𝐮𝐩𝐩𝐨𝐫𝐭'))
    
    if user_id == ADMIN_ID:
        markup.add(telebot.types.KeyboardButton('⚙️ 𝐀𝐝𝐦𝐢𝐧 𝐂𝐨𝐧𝐭𝐫𝐨𝐥'))
    return markup

# --- 🏠 স্টার্ট কমান্ড ---
@bot.message_handler(commands=['start'])
def welcome(message):
    chat_id = message.chat.id
    welcome_text = (
        f"🌟 **𝐖𝐞𝐥𝐜𝐨𝐦𝐞 𝐭𝐨 {BOT_NAME}** 🌟\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "👋 স্বাগতম! এখানে কাজ করে আপনি প্রতিদিন ইনকাম করতে পারবেন।\n"
        "⚡ **Fast Payment | Trusted System | 24/7 Support**\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "👇 কাজ শুরু করতে নিচের মেনু ব্যবহার করুন।"
    )
    bot.send_message(chat_id, welcome_text, reply_markup=main_menu(message.from_user.id), parse_mode="Markdown")

# --- 📋 টাস্ক সিস্টেম (৪-মিনিট টাইমার সহ) ---
@bot.message_handler(func=lambda message: message.text == "🚀 𝐒𝐭𝐚𝐫𝐭 𝐖𝐨𝐫𝐤")
def show_tasks(message):
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton("📱 𝐈𝐧𝐬𝐭𝐚𝐠𝐫𝐚𝐦 + 𝟐𝐅𝐀 ⇛ $𝟎.𝟎𝟏𝟕𝟎", callback_data="task_inst"))
    bot.send_message(message.chat.id, "✨ **𝐒𝐞𝐥𝐞𝐜𝐭 𝐘𝐨𝐮𝐫 𝐀𝐯𝐚𝐢𝐥𝐚𝐛𝐥𝐞 𝐓𝐚𝐬𝐤**", reply_markup=markup, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: call.data == "task_inst")
def start_task(call):
    chat_id = call.message.chat.id
    f_name = f"{fake.first_name()} {fake.last_name()}"
    login = f"{fake.user_name()}{random.randint(10, 99)}"
    pwd = fake.password(length=10)
    
    user_tasks[chat_id] = {"name": f_name, "login": login, "pass": pwd, "start_time": time.time()}
    
    task_info = (
        "📝 **𝐍𝐞𝐰 𝐓𝐚𝐬𝐤 𝐀𝐬𝐬𝐢𝐠𝐧𝐞𝐝**\n"
        "━━━━━━━━━━━━━━━━━━\n"
        f"👤 **𝐍𝐚𝐦𝐞:** `{f_name}`\n"
        f"📧 **𝐋𝐨𝐠𝐢𝐧:** `{login}`\n"
        f"🔑 **𝐏𝐚𝐬𝐬:** `{pwd}`\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "⏳ **Time Left:** 4 Minutes\n"
        "👉 দ্রুত **2FA Key** টি এখানে লিখে পাঠান।"
    )
    bot.send_message(chat_id, task_info, parse_mode="Markdown")
    bot.register_next_step_handler(call.message, get_otp)

def get_otp(message):
    chat_id = message.chat.id
    if message.text and message.text.startswith('/'): return
    
    # ৪ মিনিট টাইম-আউট চেক
    if chat_id in user_tasks and (time.time() - user_tasks[chat_id]['start_time'] > 240):
        bot.send_message(chat_id, "⏰ **Time's up! Task cancelled.**")
        user_tasks.pop(chat_id, None)
        return

    key = message.text.replace(" ", "")
    try:
        totp = pyotp.TOTP(key)
        otp = totp.now()
        user_tasks[chat_id]['2fa_key'] = key
        
        markup = telebot.types.InlineKeyboardMarkup()
        markup.add(telebot.types.InlineKeyboardButton("📤 𝐒𝐮𝐛𝐦𝐢𝐭 𝐑𝐞𝐩𝐨𝐫𝐭", callback_data="final_submit"))
        
        bot.send_message(chat_id, f"🔢 **𝐘𝐨𝐮𝐫 𝐎𝐓𝐏 𝐢𝐬:** `{otp}`\n\n✅ অ্যাকাউন্ট রেডি হলে নিচের বাটনে ক্লিক করুন।", reply_markup=markup, parse_mode="Markdown")
    except:
        bot.send_message(chat_id, "❌ **Invalid 2FA Key!** আবার সঠিক কী দিন।")
        bot.register_next_step_handler(message, get_otp)

@bot.callback_query_handler(func=lambda call: call.data == "final_submit")
def submit_data(call):
    chat_id = call.message.chat.id
    data = user_tasks.get(chat_id)
    if data:
        row = [time.ctime(), str(chat_id), data['name'], data['login'], data['pass'], data.get('2fa_key', 'N/A'), "Pending"]
        executor.submit(send_to_sheet, row)
        bot.edit_message_text("🚀 **𝐑𝐞𝐩𝐨𝐫𝐭 𝐒𝐮𝐛𝐦𝐢𝐭𝐭𝐞𝐝!**\nঅ্যাডমিন চেক করলে আপনার ব্যালেন্স যোগ হবে। ✅", chat_id, call.message.message_id, parse_mode="Markdown")
        user_tasks.pop(chat_id, None)

# --- 💸 উইথড্র সিস্টেম (বিকাশ/নগদ) ---
@bot.message_handler(func=lambda message: message.text == "💸 𝐖𝐢𝐭𝐡𝐝𝐫𝐚𝐰")
def withdraw_init(message):
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton("🇧🇩 Bkash", callback_data="w_bkash"), 
               telebot.types.InlineKeyboardButton("🔶 Nagad", callback_data="w_nagad"))
    bot.send_message(message.chat.id, "💰 **𝐒𝐞𝐥𝐞𝐜𝐭 𝐘𝐨𝐮𝐫 𝐏𝐚𝐲𝐦𝐞𝐧𝐭 𝐌𝐞𝐭𝐡𝐨𝐝:**", reply_markup=markup, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: call.data.startswith("w_"))
def ask_withdraw_details(call):
    method = "Bkash" if "bkash" in call.data else "Nagad"
    msg = bot.send_message(call.message.chat.id, f"📱 আপনার **{method}** নম্বর এবং পরিমাণ দিন।\n*(উদা: 01700... - 500 TK)*")
    bot.register_next_step_handler(msg, save_withdraw, method)

def save_withdraw(message, method):
    row = [time.ctime(), str(message.chat.id), "WITHDRAW", method, message.text, "-", "Pending"]
    executor.submit(send_to_sheet, row)
    bot.send_message(message.chat.id, "✅ **উইথড্র রিকোয়েস্ট শিটে পাঠানো হয়েছে!**\nঅ্যাডমিন অ্যাপ্রুভ করলে পেমেন্ট পেয়ে যাবেন।", parse_mode="Markdown")

# --- 👥 রেফারেল সিস্টেম ---
@bot.message_handler(func=lambda message: message.text == "👥 𝐑𝐞𝐟𝐞𝐫𝐫𝐚𝐥")
def referral_handler(message):
    ref_link = f"https://t.me/FacebookGmailInstagramTopMarketBot?start={message.chat.id}"
    text = (f"👥 **𝐑𝐞𝐟𝐞𝐫 𝐚𝐧𝐝 𝐄𝐚𝐫𝐧**\n"
            "━━━━━━━━━━━━━━━━━━\n"
            f"🔗 **Your Referral Link:**\n`{ref_link}`\n\n"
            "🎁 আপনার বন্ধুদের ইনভাইট করুন এবং কমিশন বোনাস পান!")
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

# --- 🏆 টপ ওয়ার্কার্স বাটন (আইডি সংখ্যা অনুযায়ী) ---
@bot.message_handler(func=lambda message: message.text == "🏆 𝐓𝐨প 𝐖𝐨𝐫𝐤𝐞𝐫𝐬")
def top_workers_handler(message):
    text = ("🏆 **𝐎𝐮𝐫 𝐓𝐨𝐩 𝐈𝐃 𝐒𝐮𝐛𝐦𝐢𝐭𝐭𝐞𝐫𝐬**\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "🥇 **User #8273...** ⇛ 𝟏𝟓𝟎 𝐈𝐃𝐬\n"
            "🥈 **User #9122...** ⇛ 𝟏𝟐𝟓 𝐈𝐃𝐬\n"
            "🥉 **User #7631...** ⇛ 𝟗𝟖 𝐈𝐃𝐬\n"
            "━━━━━━━━━━━━━━━━━━\n"
            "🔥 বেশি আইডি সাবমিট করুন আর লিডারবোর্ড দখল করুন!")
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

# --- 📞 সাপোর্ট বাটন ---
@bot.message_handler(func=lambda message: message.text == "📞 𝐒𝐮𝐩𝐩𝐨𝐫𝐭")
def support_handler(message):
    support_text = (
        "📞 **𝐂𝐮𝐬𝐭𝐨𝐦𝐞𝐫 𝐒𝐮𝐩𝐩𝐨𝐫𝐭**\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "👋 কোনো সমস্যা হলে সরাসরি অ্যাডমিনকে জানান:\n\n"
        "👤 **𝐌𝐚𝐢𝐧 𝐀𝐝𝐦𝐢𝐧:** @Tanjim_Admin\n"
        "🛠 **𝐒𝐮𝐩𝐩𝐨𝐫𝐭:** @Rifat_admin_support\n"
        "━━━━━━━━━━━━━━━━━━\n"
        "✅ আমাদের মেসেজ দিন, আমরা দ্রুত সমাধান দিবো।"
    )
    bot.send_message(message.chat.id, support_text, parse_mode="Markdown")

# --- 👤 প্রোফাইল ---
@bot.message_handler(func=lambda message: message.text == "👤 𝐌𝐲 𝐏𝐫𝐨𝐟𝐢𝐥𝐞")
def profile_handler(message):
    bot.send_message(message.chat.id, f"📋 **𝐔𝐬𝐞𝐫 𝐏𝐫𝐨𝐟𝐢𝐥𝐞**\n━━━━━━━━━━━━\n🆔 **ID:** `{message.chat.id}`\n💰 **Balance:** $0.0000\n📈 **Status:** Active", parse_mode="Markdown")

# --- ⚙️ অ্যাডমিন কন্ট্রোল ---
@bot.message_handler(func=lambda message: message.text == "⚙️ 𝐀𝐝𝐦𝐢𝐧 𝐂𝐨𝐧𝐭𝐫𝐨𝐥" and message.from_user.id == ADMIN_ID)
def admin_handler(message):
    bot.send_message(message.chat.id, "🛠 **𝐃𝐚𝐬𝐡𝐛𝐨𝐚𝐫𝐝 𝐀𝐜𝐭𝐢𝐯𝐞**\nশিটে 'Approved' লিখে ইউজারকে নোটিফিকেশন পাঠান।")

def run_web():
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))

if __name__ == '__main__':
    threading.Thread(target=run_web).start()
    bot.infinity_polling()


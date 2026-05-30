"""
🕌 بوت قناة "اقرأ وارتق ورتّل" - منهج التجويد
======================================================
المتطلبات:
    pip install python-telegram-bot

الإعداد:
    1. روح @BotFather على تيليجرام
    2. اكتب /newbot وسمّي البوت
    3. انسخ التوكن وحطه مكان YOUR_BOT_TOKEN أدناه
    4. شغّل: python tajweed_bot.py
"""

import logging
import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ============================================================
# ⚙️  الإعدادات — ضع توكن البوت هنا
# ============================================================
BOT_TOKEN = os.environ.get("BOT_TOKEN")
# ============================================================
# 📚  محتوى المنهج
# ============================================================

WELCOME_MESSAGES = [
    "🌟 أهلاً وسهلاً بك في رحلتك مع القرآن الكريم!\nهنا ستتعلم أحكام التجويد خطوة بخطوة 🕌",
    "✨ بسم الله نبدأ رحلة التجويد!\nأهلاً بك في قناة *اقرأ وارتق ورتّل* 📖",
    "🌸 مرحباً بك يا طالب العلم!\nكل خطوة تخطوها هنا تقربك من إتقان كلام الله 💚",
    "🎓 أهلاً بك في عالم التجويد!\nتعلّم، ارتقِ، ورتّل كما يُحبّ الله ورسوله 🌙",
]

MOTIVATIONAL_MESSAGES = [
    "💪 «خَيْرُكُمْ مَنْ تَعَلَّمَ القُرْآنَ وَعَلَّمَهُ» — صدق رسول الله ﷺ\nواصل تعلمك، أنت على الطريق الصحيح! 🌟",
    "🌸 كل حرف تتعلمه في التجويد هو نور في قلبك ✨\nلا تتوقف، الإتقان يحتاج صبراً وأنت قادر!",
    "📖 القرآن شريف فأشرف نفسك بتلاوته بإتقان 💚\nاليوم أفضل من أمس، وغداً أفضل من اليوم!",
    "🕌 تَعَلُّم التجويد عبادة بذاتها 🤍\nكل جلسة علم تُكتب لك في ميزان الحسنات!",
    "🌙 الصعوبة في البداية طبيعية، كل الحفّاظ مرّوا منها 🌟\nاستمر وستجد الطلاقة قريباً إن شاء الله!",
]

SCHEDULE = """
📅 *جدول دروس التجويد الأسبوعي*
━━━━━━━━━━━━━━━━━━━━
🟢 السبت   — مقدمة الدرس الجديد
📖 الاثنين  — شرح وأمثلة تطبيقية  
✍️ الأربعاء — مراجعة وتمارين
🎤 الجمعة  — تسميع وتقييم

⏰ مواعيد البث: بعد صلاة المغرب
━━━━━━━━━━━━━━━━━━━━
📌 تابع القناة لعدم تفويت أي درس!
"""

CURRICULUM = """
📚 *منهج التجويد الكامل*
━━━━━━━━━━━━━━━━━━━━

*المستوى الأول — الأساسيات* 🟢
├ مخارج الحروف
├ صفات الحروف
└ أحكام النون الساكنة والتنوين

*المستوى الثاني — الأحكام* 🟡
├ أحكام الميم الساكنة
├ المدود وأنواعها
└ أحكام الراء واللام

*المستوى الثالث — الإتقان* 🔴
├ أحكام الوقف والابتداء
├ التفخيم والترقيق
└ تطبيق عملي على السور

━━━━━━━━━━━━━━━━━━━━
📌 استخدم /lesson لعرض درس محدد
"""

LESSONS = {
    "1": {
        "title": "📗 مخارج الحروف",
        "content": """
*الدرس الأول: مخارج الحروف*
━━━━━━━━━━━━━━━━━━
المخرج هو الموضع الذي يخرج منه الحرف.

*المخارج الرئيسية:*
🔸 الجوف — أحرف المد (ا، و، ي)
🔸 الحلق — (ء، ه، ع، ح، غ، خ)
🔸 اللسان — معظم الحروف
🔸 الشفتان — (ب، م، و، ف)
🔸 الخيشوم — الغنة في (ن، م)

💡 *تذكّر:* إتقان المخارج أساس التجويد كله!
""",
    },
    "2": {
        "title": "📘 النون الساكنة والتنوين",
        "content": """
*الدرس الثاني: أحكام النون الساكنة والتنوين*
━━━━━━━━━━━━━━━━━━
لها أربعة أحكام:

*1️⃣ الإظهار* — عند حروف الحلق (ء ه ع ح غ خ)
مثال: مَنْ آمَنَ

*2️⃣ الإدغام* — عند (ي ر م ل و ن)
مثال: مَن يَقُول → مَيَّقول

*3️⃣ الإقلاب* — عند حرف الباء فقط
مثال: أَنبِئهم → أَمبِئهم

*4️⃣ الإخفاء* — عند باقي الحروف الـ15
مثال: مَنْ كَفَر

💡 *تلميح:* جمع حروف الإظهار في: أخي هاك علماً حازه غير خاسر
""",
    },
    "3": {
        "title": "📙 المدود",
        "content": """
*الدرس الثالث: المدود وأنواعها*
━━━━━━━━━━━━━━━━━━
المد: إطالة الصوت بحرف المد.

*أنواع المد:*

🔵 *المد الطبيعي* — حركتان
مثال: قَالَ، يَقُولُ، قِيلَ

🟢 *مد المتصل* — 4-5 حركات (واجب)
مثال: جَاءَ، سُوءَ

🟡 *مد المنفصل* — 4-5 حركات (جائز)
مثال: يَا أَيُّهَا

🔴 *مد اللازم* — 6 حركات
مثال: الضَّالِّين، طه

💡 *قاعدة ذهبية:* كلما اشتد السبب زاد المد!
""",
    },
}

INFO = """
📖 *قناة اقرأ وارتق ورتّل*
━━━━━━━━━━━━━━━━━━━━

🎯 *هدفنا:* تعليم التجويد بأسلوب مبسّط لكل المستويات

👩‍🏫 *المعلمة:* متخصصة في علوم القرآن الكريم

📌 *ما ستجده هنا:*
• شروحات مبسّطة بالصوت والصورة
• تمارين تطبيقية لكل درس
• تصحيح التلاوة مباشرة
• شهادات إتمام المستوى

🌟 *لأن كلام الله يستحق الإتقان*
━━━━━━━━━━━━━━━━━━━━
"""

CONTACT = """
📬 *تواصل معنا*
━━━━━━━━━━━━━━━━━━━━
لأي استفسار أو تسجيل:

📩 راسلي مباشرة على تيليجرام
🕐 أوقات الرد: ٩ص — ١٠م

━━━━━━━━━━━━━━━━━━━━
نسعد بتواصلك دائماً 💚
"""

# ============================================================
# 🤖  وظائف البوت
# ============================================================

logging.basicConfig(level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = random.choice(WELCOME_MESSAGES)
    keyboard = [
        [
            InlineKeyboardButton("📚 المنهج", callback_data="curriculum"),
            InlineKeyboardButton("📅 الجدول", callback_data="schedule"),
        ],
        [
            InlineKeyboardButton("📖 الدروس", callback_data="lessons_menu"),
            InlineKeyboardButton("ℹ️ عن القناة", callback_data="info"),
        ],
        [
            InlineKeyboardButton("💪 همسة تحفيز", callback_data="motivate"),
            InlineKeyboardButton("📬 تواصل", callback_data="contact"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        f"{msg}\n\n🎛️ اختر ما تريد من القائمة:",
        parse_mode="Markdown",
        reply_markup=reply_markup,
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = """
🤖 *أوامر البوت — اقرأ وارتق ورتّل*
━━━━━━━━━━━━━━━━━━━━
/start     — القائمة الرئيسية
/help      — قائمة الأوامر
/curriculum — منهج التجويد الكامل
/schedule  — جدول الدروس الأسبوعي
/lesson 1  — عرض درس محدد (1، 2، أو 3)
/info      — معلومات عن القناة
/contact   — تواصل مع المعلمة
/motivate  — همسة تحفيزية 💚
━━━━━━━━━━━━━━━━━━━━
"""
    await update.message.reply_text(text, parse_mode="Markdown")


async def curriculum(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(CURRICULUM, parse_mode="Markdown")


async def schedule(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(SCHEDULE, parse_mode="Markdown")


async def lesson(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        text = "📖 *اختر رقم الدرس:*\n`/lesson 1` — مخارج الحروف\n`/lesson 2` — النون الساكنة\n`/lesson 3` — المدود"
        await update.message.reply_text(text, parse_mode="Markdown")
        return
    num = context.args[0]
    if num in LESSONS:
        l = LESSONS[num]
        await update.message.reply_text(f"*{l['title']}*\n{l['content']}", parse_mode="Markdown")
    else:
        await update.message.reply_text("⚠️ رقم الدرس غير صحيح. اختر بين 1 و 2 و 3.")


async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(INFO, parse_mode="Markdown")


async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(CONTACT, parse_mode="Markdown")


async def motivate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = random.choice(MOTIVATIONAL_MESSAGES)
    await update.message.reply_text(msg, parse_mode="Markdown")


# ---- Inline keyboard callbacks ----
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "curriculum":
        await query.message.reply_text(CURRICULUM, parse_mode="Markdown")
    elif data == "schedule":
        await query.message.reply_text(SCHEDULE, parse_mode="Markdown")
    elif data == "info":
        await query.message.reply_text(INFO, parse_mode="Markdown")
    elif data == "contact":
        await query.message.reply_text(CONTACT, parse_mode="Markdown")
    elif data == "motivate":
        await query.message.reply_text(random.choice(MOTIVATIONAL_MESSAGES), parse_mode="Markdown")
    elif data == "lessons_menu":
        keyboard = [
            [InlineKeyboardButton(f"{v['title']}", callback_data=f"lesson_{k}")]
            for k, v in LESSONS.items()
        ]
        await query.message.reply_text(
            "📖 *اختر الدرس:*",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup(keyboard),
        )
    elif data.startswith("lesson_"):
        num = data.split("_")[1]
        l = LESSONS[num]
        await query.message.reply_text(f"*{l['title']}*\n{l['content']}", parse_mode="Markdown")


# ============================================================
# 🚀  تشغيل البوت
# ============================================================

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("curriculum", curriculum))
    app.add_handler(CommandHandler("schedule", schedule))
    app.add_handler(CommandHandler("lesson", lesson))
    app.add_handler(CommandHandler("info", info))
    app.add_handler(CommandHandler("contact", contact))
    app.add_handler(CommandHandler("motivate", motivate))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("✅ البوت شغّال! اضغط Ctrl+C للإيقاف.")
    app.run_polling()


if __name__ == "__main__":
    main()

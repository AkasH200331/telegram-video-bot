import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.environ.get('8832772915:AAEO2FzR4jISNYYWzMsvNndOlWHxFmt_t_w')  # Railway එකෙන් token එක ගන්නේ මෙහෙම

AD_LINKS = [
    "https://www.effectivecpmnetwork.com/j1z3rpenuu?key=8d6d57cb502e8ba35f98f0a811e3598c",
    "https://www.effectivecpmnetwork.com/vjn9tcma8s?key=824e2a526e95b389f6e588de40df789a"
]

CHANNEL_ID = -100xxxxxxxxxx  # ඔයාගේ Channel ID
VIDEO_MESSAGE_ID = 123       # Video Message ID  
REQUIRED_CLICKS = 3

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['clicks'] = 0
    await send_main_menu(update.message, context)

async def send_main_menu(message, context):
    clicks = context.user_data.get('clicks', 0)
    text = f"🎬 Video එක unlock කරන්න\n\n📊 Progress: {clicks}/{REQUIRED_CLICKS}"
    keyboard = [[InlineKeyboardButton(f"🎁 Offer {clicks + 1} බලන්න", callback_data="get_offer")]]
    await message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    clicks = context.user_data.get('clicks', 0)
    clicks += 1
    context.user_data['clicks'] = clicks
    
    if clicks >= REQUIRED_CLICKS:
        await query.edit_message_text("✅ සම්පූර්ණයි! Video එක එවනවා...")
        try:
            await context.bot.copy_message(
                chat_id=query.message.chat_id,
                from_chat_id=CHANNEL_ID,
                message_id=VIDEO_MESSAGE_ID
            )
            context.user_data['clicks'] = 0
        except Exception as e:
            await query.message.reply_text(f"❌ Error: {e}")
    else:
        ad_link = AD_LINKS[(clicks - 1) % len(AD_LINKS)]
        keyboard = [
            [InlineKeyboardButton("🔗 Ad එක බලන්න", url=ad_link)],
            [InlineKeyboardButton(f"➡️ ඊළඟ Offer එකට", callback_data="get_offer")]
        ]
        await query.edit_message_text(
            text=f"✅ Offer {clicks} Done!\n📊 Progress: {clicks}/{REQUIRED_CLICKS}",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("Bot එක Run වෙනවා...")
    await app.run_polling()

if __name__ == '__main__':
    asyncio.run(main())
from telegram import Update
from telegram.ext import Application, MessageHandler, filters

TOKEN = "8731006011:AAHmm4zgnsXGRQ0eMUEthW5I7UHOJuN-jIo"
ADMIN_ID = 5343326890

async def handle_message(update: Update, context):
    if update.message is None:
        return
    user = update.effective_user
    msg = update.message
    if msg.text:
        text = f"👤 {user.full_name} (ID: {user.id})\n\n{msg.text}"
        await context.bot.send_message(ADMIN_ID, text)
    else:
        await msg.forward(ADMIN_ID)

async def handle_reply(update: Update, context):
    if update.message.reply_to_message is None:
        return
    try:
        replied = update.message.reply_to_message
        if "ID:" in (replied.text or ""):
            user_id = int(replied.text.split("ID:")[-1].split(")")[0].strip())
            await update.message.copy(chat_id=user_id)
    except:
        pass

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.REPLY & filters.ChatType.PRIVATE, handle_reply))
    print("✅ 双向机器人已启动")
    app.run_polling()

if __name__ == "__main__":
    main()

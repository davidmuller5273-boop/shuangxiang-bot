from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = "8731006011:AAHmm4zgnsXGRQ0eMUEthW5I7UHOJuN-jIo"
ADMIN_ID = 5343326890

async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    msg = update.message
    header = f"👤 {user.full_name} (ID: {user.id})\n\n"
    
    if msg.text:
        await context.bot.send_message(ADMIN_ID, header + msg.text)
    else:
        await msg.forward(ADMIN_ID)

async def reply_to_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.reply_to_message:
        return
    
    replied = update.message.reply_to_message
    try:
        # 提取用户ID
        if "ID:" in (replied.text or ""):
            user_id = int(replied.text.split("ID:")[-1].split(")")[0].strip())
            await update.message.copy(chat_id=user_id)
            print(f"已成功回复用户: {user_id}")
        else:
            await update.message.reply_text("❌ 请回复带ID的消息")
    except Exception as e:
        await update.message.reply_text(f"回复失败: {str(e)}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & ~filters.COMMAND, forward_to_admin))
    app.add_handler(MessageHandler(filters.REPLY & filters.ChatType.PRIVATE, reply_to_user))
    
    print("✅ 最终版双向机器人启动")
    app.run_polling()

if __name__ == "__main__":
    main()

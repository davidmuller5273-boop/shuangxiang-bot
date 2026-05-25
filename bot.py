from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = "8731006011:AAHmm4zgnsXGRQ0eMUEthW5I7UHOJuN-jIo"
ADMIN_ID = 5343326890

async def forward_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    msg = update.message
    
    header = f"👤 {user.full_name} (ID:{user.id})\n\n"
    
    if msg.text:
        await context.bot.send_message(ADMIN_ID, header + msg.text)
    else:
        await msg.forward(ADMIN_ID)

async def reply_to_user(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.reply_to_message:
        return
    
    # 直接复制回复的消息给原始用户
    replied = update.message.reply_to_message
    try:
        # 从 header 提取用户ID
        if "ID:" in (replied.text or ""):
            user_id = int(replied.text.split("ID:")[1].split(")")[0].strip())
            await update.message.copy(chat_id=user_id)
        else:
            # 备用方案
            await update.message.copy(chat_id=replied.chat_id)
    except:
        await update.message.reply_text("❌ 回复失败，请确保回复的是带ID的消息")

def main():
    app = Application.builder().token(TOKEN).build()
    
    # 用户发消息
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & ~filters.COMMAND, forward_to_admin))
    # 管理员回复
    app.add_handler(MessageHandler(filters.REPLY & filters.ChatType.PRIVATE, reply_to_user))
    
    print("🤖 双向机器人启动中...")
    app.run_polling()

if __name__ == "__main__":
    main()

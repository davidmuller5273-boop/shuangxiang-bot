from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = "8731006011:AAHmm4zgnsXGRQ0eMUEthW5I7UHOJuN-jIo"
ADMIN_ID = 5343326890

user_mapping = {}  # 保存用户ID映射

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """用户消息 → 转发给你"""
    if update.message is None:
        return
    
    user = update.effective_user
    msg = update.message
    
    # 保存映射
    user_mapping[user.id] = user.id
    
    header = f"👤 **{user.full_name}** (ID: {user.id})\n\n"
    
    if msg.text:
        await context.bot.send_message(ADMIN_ID, header + msg.text)
    else:
        await msg.forward(ADMIN_ID)
        if msg.caption:
            await context.bot.send_message(ADMIN_ID, header + msg.caption)

async def handle_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """你回复 → 发回用户"""
    if not update.message or not update.message.reply_to_message:
        return
    
    replied = update.message.reply_to_message
    
    try:
        # 提取用户ID
        if "ID:" in (replied.text or ""):
            user_id = int(replied.text.split("ID:")[-1].split(")")[0].strip())
            await update.message.copy(chat_id=user_id)
            print(f"✅ 已回复给用户 {user_id}")
        else:
            await update.message.reply_text("❌ 无法识别用户ID，请确保回复带ID的消息")
    except Exception as e:
        await update.message.reply_text(f"❌ 回复出错: {str(e)}")

def main():
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.REPLY & filters.ChatType.PRIVATE, handle_reply))
    
    print("✅ 优化双向机器人已启动")
    app.run_polling()

if __name__ == "__main__":
    main()

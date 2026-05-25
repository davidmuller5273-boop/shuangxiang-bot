from telegram import Update
from telegram.ext import Application, MessageHandler, filters

TOKEN = "8731006011:AAHmm4zgnsXGRQ0eMUEthW5I7UHOJuN-jIo"
ADMIN_ID = 5343326890

async def handle_message(update: Update, context):
    """用户发消息 → 转发给你"""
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
    """你回复消息 → 发回给用户"""
    if update.message.reply_to_message is None:
        return
    
    try:
        replied_msg = update.message.reply_to_message
        # 尝试提取用户ID
        if "ID:" in (replied_msg.text or ""):
            user_id_str = replied_msg.text.split("ID:")[-1].split(")")[0].strip()
            user_id = int(user_id_str)
            await update.message.copy(chat_id=user_id)
        else:
            # 如果没找到ID，尝试直接用原聊天ID
            await update.message.copy(chat_id=replied_msg.chat_id)
    except Exception as e:
        await update.message.reply_text(f"❌ 回复失败: {str(e)}")

def main():
    app = Application.builder().token(TOKEN).build()
    
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & ~filters.COMMAND, handle_message))
    app.add_handler(MessageHandler(filters.REPLY & filters.ChatType.PRIVATE, handle_reply))
    
    print("✅ 双向机器人已启动（优化版）")
    app.run_polling()

if __name__ == "__main__":
    main()

from telegram import Bot
import schedule
import time
import asyncio
from datetime import datetime
import os

# Lấy config từ biến môi trường
BOT_TOKEN = os.environ.get('BOT_TOKEN', 'YOUR_TOKEN_HERE')
CHAT_ID = os.environ.get('CHAT_ID', 'YOUR_CHAT_ID_HERE')

def get_message():
    message = """Chào mừng bạn đến nhóm Forex Việt Nam 👋
AD không bao giờ nhắn tin cho bạn trước 🆘🆘🆘
➡️2 Username chính: @SpeSinh - @Anh_Zai_Ho_Ma

Vào nhóm VIP để có nhiều kèo và XXX tài khoản hơn ➡️ ĐĂNG KÝ https://t.me/ForexVietNam9/4 🌍

Nhóm chuyên CRYPTO ➡️ NHẤP TẠI ĐÂY https://t.me/Congdongtradecoin8"""
    return message

async def send_message():
    try:
        bot = Bot(token=BOT_TOKEN)
        message = get_message()
        await bot.send_message(chat_id=CHAT_ID, text=message)
        current_time = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        print(f"✅ Đã gửi tin nhắn lúc {current_time}")
    except Exception as e:
        print(f"❌ Lỗi: {e}")

def job():
    asyncio.run(send_message())

schedule.every(2).hours.do(job)

if __name__ == "__main__":
    print("🚀 BOT FOREX VIỆT NAM ĐÃ KHỞI ĐỘNG!")
    print(f"⏰ Gửi tin nhắn mỗi 2 giờ")
    print(f"📱 Chat ID: {CHAT_ID}")
    
    job()  # Gửi ngay
    
    while True:
        schedule.run_pending()
        time.sleep(60)

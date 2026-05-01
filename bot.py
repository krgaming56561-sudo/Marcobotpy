import telebot
import time

# Yahan apni details dalein
BOT_TOKEN = '8731846688:AAH4DD3YQZvdev1b7bif58dLdFp6z04ylhg'
ADMIN_ID = 2099101659  # Remove quotes - should be integer

bot = telebot.TeleBot(8731846688:AAH4DD3YQZvdev1b7bif58dLdFp6z04ylhg)

# Start command ka reply
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Hello! Aap yahan koi bhi photo, file ya message bhej sakte hain.")

# Har tarah ke message (photo, text, video) ko admin ko forward karne ka logic
@bot.message_handler(content_types=['text', 'photo', 'video', 'document', 'audio'])
def forward_to_admin(message):
    try:
        # Message ko aapke personal ID par forward karta hai
        bot.forward_message(ADMIN_ID, message.chat.id, message.message_id)
        
        # User ko confirmation message (optional)
        bot.reply_to(message, "Aapki message receive ho gayi hai!")
    except Exception as e:
        print(f"Error: {e}")
        # Don't send error details to user for security
        bot.reply_to(message, "Message bhejne mein koi error aa gaya. Kuch der baad try karein.")

# Add error handler for polling
def main():
    print("Bot start ho gaya hai...")
    while True:
        try:
            bot.infinity_polling(timeout=10, long_polling_timeout=5)
        except Exception as e:
            print(f"Polling error: {e}")
            time.sleep(5)

if __name__ == "__main__":
    main()
    
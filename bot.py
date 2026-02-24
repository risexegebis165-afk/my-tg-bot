import telebot
from yt_dlp import YoutubeDL
import os

TOKEN = '7988731565:AAGzMDLZEVVBCmgv4oEkfBahbDSV351k5a8'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "বটটি অনলাইনে আছে! লিঙ্ক দিন।")

@bot.message_handler(func=lambda m: True)
def download_video(message):
    url = message.text
    msg = bot.reply_to(message, "ডাউনলোড হচ্ছে... একটু অপেক্ষা করুন।")
    try:
        ydl_opts = {
            'format': 'best[height<=480][ext=mp4]/best', # সাইজ ছোট রাখার জন্য
            'outtmpl': 'video.mp4',
            'noplaylist': True,
        }
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        with open('video.mp4', 'rb') as video:
            bot.send_video(message.chat.id, video)
        os.remove('video.mp4')
    except Exception as e:
        bot.reply_to(message, f"সমস্যা হয়েছে। খুব বড় ফাইল হলে সার্ভারে মেমোরি লিমিট শেষ হতে পারে।")

bot.polling(none_stop=True)

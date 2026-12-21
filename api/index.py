import os
import telebot
from flask import Flask, request

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(9141910184:AAFR-4dUhkzZDFp_xyq1-48V63lED7FrCJU)
app = Flask(__name__)

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "Bienvenue sur Nexus Bus 🚌\n\nTape :\n/prix - voir les prix\n/horaires - voir les horaires\n/formation - voir la formation\n/article - lire mon article\n/contact - me contacter")

@bot.message_handler(commands=['prix'])
def prix(m):
    bot.reply_to(m, "💰 PRIX NEXUS BUS\n\nDouala - Yaoundé : 5000 FCFA\nBafoussam - Douala : 4000 FCFA\nBafoussam - Yaoundé : 4500 FCFA")

@bot.message_handler(commands=['horaires'])
def horaires(m):
    bot.reply_to(m, "🕐 HORAIRES\n\nDépart tous les jours : 6h, 9h, 14h\nRéserve ta place avec /contact")

@bot.message_handler(commands=['formation'])
def formation(m):
    bot.reply_to(m, "🎓 Formation Nexus Bus : 7 jours pour créer ton site avec ton téléphone, sans ordinateur.\n\nPrix : 5000 FCFA\nTu apprends à mettre ton business en ligne, trouver des clients, et être payé.\n\nPour t'inscrire, tape /contact")

@bot.message_handler(commands=['article'])
def article(m):
    bot.reply_to(m, "📰 Lis mon article ici : https://nexusbus.vercel.app\n\n95% des gens ne savent pas ça. Tu vas faire partie des 5%.")

@bot.message_handler(commands=['contact'])
def contact(m):
    bot.reply_to(m, "📞 Pour me contacter :\n\nÉcris-moi sur WhatsApp : +237 6XX XX XX XX\nDis-moi 'Je viens de ton bot' et je te réponds.")

@bot.message_handler(commands=['site'])
def site(m):
    bot.reply_to(m, "🌐 Mon site : https://nexusbus.vercel.app")

@app.route('/', methods=['GET', 'POST'])
@app.route('/<path:path>', methods=['GET', 'POST'])
def handle(path=None):
    if request.method == 'POST':
        json_data = request.get_json()
        if json_data:
            update = telebot.types.Update.de_json(json_data)
            bot.process_new_updates([update])
        return "OK", 200
    return "Bot Nexus Bus en ligne !"

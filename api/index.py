import os
import telebot
from flask import Flask, request

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN, threaded=False)
app = Flask(__name__)


@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(
        m,
        "Salut, bienvenue chez Nexus Bus 👋\n"
        "Je suis le bot de Nexus Bus, je travaille même quand le patron dort.\n\n"
        "Tape :\n"
        "/prix - Pour voir les prix des sites\n"
        "/formation - Pour voir la formation\n"
        "/article - Pour lire mon article sur les bots\n"
        "/contact - Pour parler à un humain"
    )


@bot.message_handler(commands=['prix'])
def prix(m):
    bot.reply_to(
        m,
        "Voici mes prix Nexus Bus :\n"
        "✅ Site simple (1 page) : 20.000F\n"
        "✅ Site boutique : 50.000F\n"
        "✅ Bot Telegram pour ta boutique : 30.000F\n\n"
        "Pour commander, tape /contact"
    )


@bot.message_handler(commands=['formation'])
def formation(m):
    bot.reply_to(
        m,
        "Formation Nexus Bus : 7 jours pour créer ton site avec ton téléphone, sans ordinateur.\n"
        "Prix : 5.000F\n"
        "Tu apprends : créer un site, le mettre en ligne, trouver des clients.\n"
        "Pour t'inscrire, tape /contact"
    )


@bot.message_handler(commands=['article'])
def article(m):
    bot.reply_to(
        m,
        "Tu veux savoir comment gagner de l'argent en CRÉANT des bots, pas en CLIQUANT dessus ?\n"
        "Lis mon article ici : https://nexus-bus-dusky.vercel.app\n\n"
        "95% des gens ne savent pas ça. Tu vas faire partie des 5%."
    )


@bot.message_handler(commands=['contact'])
def contact(m):
    bot.reply_to(
        m,
        "Pour me parler directement, écris-moi sur WhatsApp : 699243645\n"
        "Dis-moi juste « Salut Nexus Bus, je viens de ton bot Telegram »."
    )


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

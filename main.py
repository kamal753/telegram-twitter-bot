import os
import tweepy
from telegram.ext import Updater, CommandHandler

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")
ACCESS_TOKEN_SECRET = os.getenv("ACCESS_TOKEN_SECRET")
BOT_TOKEN = os.getenv("BOT_TOKEN")

auth = tweepy.OAuthHandler(API_KEY, API_SECRET)
auth.set_access_token(ACCESS_TOKEN, ACCESS_TOKEN_SECRET)
api = tweepy.API(auth)

def retweet(update, context):
    try:
        if len(context.args) == 0:
            update.message.reply_text("Use: /retweet <tweet_link>")
            return

        tweet_url = context.args[0]
        tweet_id = tweet_url.split("/")[-1]
        api.retweet(tweet_id)

        update.message.reply_text("Retweet ho gaya!")
    except Exception as e:
        update.message.reply_text(f"Error: {e}")

def like(update, context):
    try:
        if len(context.args) == 0:
            update.message.reply_text("Use: /like <tweet_link>")
            return

        tweet_url = context.args[0]
        tweet_id = tweet_url.split("/")[-1]
        api.create_favorite(tweet_id)

        update.message.reply_text("Like ho gaya!")
    except Exception as e:
        update.message.reply_text(f"Error: {e}")

def both(update, context):
    try:
        if len(context.args) == 0:
            update.message.reply_text("Use: /both <tweet_link>")
            return

        tweet_url = context.args[0]
        tweet_id = tweet_url.split("/")[-1]

        api.retweet(tweet_id)
        api.create_favorite(tweet_id)

        update.message.reply_text("Retweet + Like done!")
    except Exception as e:
        update.message.reply_text(f"Error: {e}")

updater = Updater(BOT_TOKEN, use_context=True)
dispatcher = updater.dispatcher

dispatcher.add_handler(CommandHandler("retweet", retweet))
dispatcher.add_handler(CommandHandler("like", like))
dispatcher.add_handler(CommandHandler("both", both))

updater.start_polling()
updater.idle()

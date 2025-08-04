from telegram import Update
from telegram.ext import CallbackContext

def echo_start(update:Update,context:CallbackContext):
    update.message.reply_text(f"Salom {update.message.from_user.first_name} botimimizga xush kelibsiz")

def echo_help(update: Update,context: CallbackContext):
    update.message.reply_text("Sizga qanday yordam kerak")
    
def echo_text(update: Update,context: CallbackContext):
    text =  update.message.text
    update.message.reply_text(text=text)
    
def echo_contact(update: Update,context: CallbackContext):
    contact = update.message.contact
    
    update.message.reply_contact(
        phone_number=contact.phone_number,
        first_name = contact.first_name,
    )

def echo_stiker(update:Update, context : CallbackContext):
    stiker = update.message.sticker.emoji
    update.message.reply_sticker(sticker=stiker) 
    
def echo_voice(update:Update, context : CallbackContext):
    voice = update.message.voice.file_id
    update.message.reply_voice(voice=voice)
    
def echo_audio(update:Update, context : CallbackContext):
    audio = update.message.audio.file_id
    update.message.reply_audio(audio=audio)
    
def echo_video(update:Update, context: CallbackContext):
    video = update.message.video
    update.message.reply_video(video=video)
    
def echo_photo(update:Update, context: CallbackContext):
    photo = update.message.photo[0]
    update.message.reply_photo(photo=photo)
    
def echo_dice(update:Update, context: CallbackContext):
    dice = update.message.dice.emoji
    update.message.reply_dice(emoji = dice)
    
def echo_location(update:Update, context: CallbackContext):
    latitude = update.message.location.latitude
    longitude = update.message.location.longitude
    
    update.message.reply_location(latitude=latitude,longitude=longitude)

from telegram.ext import Updater,CommandHandler,MessageHandler,Filters
from config import TOKEN
from function import echo_start,echo_help,echo_text,echo_contact,echo_stiker,echo_voice,echo_audio,echo_video,echo_photo,echo_dice,echo_location

def main()->None:
    updater =  Updater(TOKEN)
    dispatcher = updater.dispatcher

    #commandhandler   
    dispatcher.add_handler(CommandHandler("start",echo_start))
    dispatcher.add_handler(CommandHandler("help",echo_help))

    #Messagehandler
    dispatcher.add_handler(MessageHandler(Filters.text,echo_text))
    dispatcher.add_handler(MessageHandler(Filters.contact,echo_contact))
    dispatcher.add_handler(MessageHandler(Filters.sticker,echo_stiker ))
    dispatcher.add_handler(MessageHandler(Filters.voice,echo_voice))
    dispatcher.add_handler(MessageHandler(Filters.audio,echo_audio))
    dispatcher.add_handler(MessageHandler(Filters.video, echo_video))
    dispatcher.add_handler(MessageHandler(Filters.photo, echo_photo))
    dispatcher.add_handler(MessageHandler(Filters.dice, echo_dice))
    dispatcher.add_handler(MessageHandler(Filters.location, echo_location))

    updater.start_polling()
    updater.idle()
    
if __name__ == "__main__":
    main() 
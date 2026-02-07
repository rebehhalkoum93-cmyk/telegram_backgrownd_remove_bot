
from telegram.ext import ApplicationBuilder,CommandHandler,ContextTypes,MessageHandler,filters
from telegram import Update
import os 
from PIL import Image
from rembg import remove
TOKEN="7835767066:AAE53bR04GUma9NfFeUnt9kgVMrcXUlw1MM"
async def help(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await context.bot.send_message(chat_id=update.message.chat_id,text='hi ana rebeh kifah n3awnek clicki hna /start')
async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
   await context.bot.send_message(chat_id=update.message.chat_id,text='ab3t photo/start')
#-----------------------------------------------
async def proccess_img(photoname:str):
   name,_=os.path.splitext(photoname)
   output_path=f'/proccessed/{name}.png'
   input=Image.open(f'/temp/{photoname}')
   output=remove(input)
   output.save(output_path)
   os.remove(f'/temp/{photoname}')
   return output_path
   #-----------------------------------------------
async def handle_mess(update:Update,context:ContextTypes.DEFAULT_TYPE):
  if filters.PHOTO.check_update(update):
    file_id=update.message.photo[-1].file_id
    unique_file_id=update.message.photo[-1].file_unique_id
    photo_name=f'{unique_file_id}.jpg'
  elif filters.Document.IMAGE.check_update(update):
    file_id=update.message.document.file_id
    _,f_ext=os.path.splitext(update.message.document.file_name)
    unique_file_id=update.message.document.file_unique_id
    photo_name=f'{unique_file_id}.{f_ext}'

  photo_file= await context.bot.get_file(file_id)
  await photo_file.download_to_drive(custom_path=f'./temp/{photo_name}')
  await context.bot.send_message(chat_id=update.message.chat_id,text='astna chwya brk ...')
  proccessed= await proccess_img(photo_name)
  await context.bot.send_document(chat_id=update.message.chat_id,document=proccessed)
  os.remove(proccessed)
if __name__ == "__main__":
   application=ApplicationBuilder().token(TOKEN).build()
   start_hundler=CommandHandler('start',start)
   help_hundler=CommandHandler('help',help)
   messageandler=MessageHandler(filters.PHOTO | filters.Document.IMAGE,handle_mess)
   application.add_handler(help_hundler)
   application.add_handler(start_hundler)
   application.add_handler(messageandler)
   application.run_polling()
   
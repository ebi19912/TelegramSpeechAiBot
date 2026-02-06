import tkinter as tk
from tkinter import scrolledtext
from threading import Thread
from telegram import Bot
import asyncio

# ******************* تنظیمات تلگرام *******************
TOKEN = ":"
bot = Bot(TOKEN)
chat_id = 109348564
last_update_id = 0  # 🔸 ردیابی آخرین آپدیت

# ******************* رابط گرافیکی *******************
class TelegramGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ربات تلگرام")
        self.root.geometry("400x500")

        # ناحیه نمایش چت
        self.chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled')
        self.chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        # فریم ورودی پیام
        frame = tk.Frame(root)
        frame.pack(padx=10, pady=10, fill=tk.X)

        self.message_entry = tk.Entry(frame, font=('Arial', 12))
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.message_entry.bind("<Return>", self.send_message)

        send_button = tk.Button(frame, text="ارسال", command=self.send_message)
        send_button.pack(side=tk.RIGHT)

    def send_message(self, event=None):
        user_msg = self.message_entry.get().strip()
        if user_msg:
            self.update_chat(f"شما: {user_msg}", "blue")
            self.message_entry.delete(0, tk.END)
            Thread(target=self.process_message, args=(user_msg,)).start()

    def process_message(self, message):
        global chat_id, last_update_id  # 🔸 اضافه کردن last_update_id
        try:
            async def get_response():
                nonlocal message
                global chat_id, last_update_id
                
                # دریافت chat_id اگر هنوز تنظیم نشده باشد
                if not chat_id:
                    updates = await bot.get_updates(offset=last_update_id)
                    if updates:
                        chat_id = updates[-1].message.chat_id
                        last_update_id = updates[-1].update_id  # 🔸 بهروزرسانی last_update_id

                # ارسال پیام به ربات
                await bot.send_message(chat_id=chat_id, text=message)
                
                # دریافت پاسخ ربات
                updates = await bot.get_updates(offset=last_update_id + 1)
                for update in updates:
                    if update.message and update.message.text:
                        last_update_id = update.update_id  # 🔸 بهروزرسانی last_update_id
                        return update.message.text
                return "پاسخی دریافت نشد"
            
            response = asyncio.run(get_response())
            self.update_chat(f"ربات: {response}", "green")
        except Exception as e:
            self.update_chat(f"خطا: {str(e)}", "red")

    def update_chat(self, text, color):
        self.chat_area.configure(state='normal')
        self.chat_area.insert(tk.END, text + "\n", color)
        self.chat_area.configure(state='disabled')
        self.chat_area.yview(tk.END)

# ******************* تنظیمات رنگها *******************
def setup_colors():
    root.tk_setPalette(background='#f0f0f0', foreground='black')
    root.option_add("*Font", "Arial 12")
    root.option_add("*ScrolledText*background", "white")
    root.option_add("*ScrolledText*foreground", "black")
    
    # تگهای رنگی برای چت
    gui.chat_area.tag_config("blue", foreground="#2B3A67")
    gui.chat_area.tag_config("green", foreground="#1B8734")
    gui.chat_area.tag_config("red", foreground="#FF4433")

# ******************* اجرای برنامه *******************
if __name__ == "__main__":
    root = tk.Tk()
    gui = TelegramGUI(root)
    setup_colors()
    root.mainloop()
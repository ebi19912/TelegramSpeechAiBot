import speech_recognition as sr
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.config(text="🎤 لطفاً صحبت کنید...", fg="blue")
        root.update()
        recognizer.adjust_for_ambient_noise(source)  # کاهش نویز محیط
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language="fa-IR")  # فارسی
        status_label.config(text="✅ پردازش انجام شد!", fg="green")
        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, text)
    except sr.UnknownValueError:
        messagebox.showwarning("خطا", "🤷‍♂️ نتونستم چیزی بفهمم!")
    except sr.RequestError:
        messagebox.showerror("خطای اینترنت", "❌ خطا در ارتباط با سرویس گوگل!")

# تنظیمات پنجره
root = tk.Tk()
root.title("🎙️ تبدیل گفتار به متن")
root.geometry("500x400")
root.resizable(False, False)

# تغییر فونت به BYekan (اگر روی سیستم نصب نیست، فایل TTF رو استفاده کن)
font_name = "B Yekan"
try:
    root.option_add("*Font", (font_name, 14))  # تنظیم فونت پیش‌فرض
except:
    font_name = "Tahoma"  # جایگزین در صورت نبود فونت

# بارگذاری آیکون میکروفون
mic_image = Image.open("mic.png")  # عکس میکروفون کنار فایل باشه
mic_image = mic_image.resize((50, 50), Image.LANCZOS)
mic_icon = ImageTk.PhotoImage(mic_image)

# لیبل وضعیت
status_label = tk.Label(root, text="برای شروع، دکمه را بزنید", fg="gray", font=(font_name, 12))
status_label.pack(pady=10)

# دکمه ضبط صدا
record_button = tk.Button(root, image=mic_icon, command=recognize_speech, borderwidth=0)
record_button.pack(pady=10)

# جعبه نمایش متن
text_box = tk.Text(root, wrap="word", height=10, font=(font_name, 14))
text_box.pack(pady=10, padx=20, fill="both", expand=True)

# اجرای برنامه
root.mainloop()

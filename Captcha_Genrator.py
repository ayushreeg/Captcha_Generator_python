from io import BytesIO
from tkinter import *
from random import randint
from tkinter import messagebox
from captcha.image import ImageCaptcha

# Create captcha image object
image = ImageCaptcha(
    fonts=[
        "fonts/ChelseaMarketsr.ttf",
        "fonts/DejaVuSanssr.ttf",
    ]
)

# Generate first captcha
captcha_text = str(randint(100000, 999999))
image.write(captcha_text, "out.png")


def verify():
    global captcha_text
    user_input = t1.get("1.0", END).strip()

    if user_input == captcha_text:
        messagebox.showinfo("Success", "Verified ✅")
    else:
        messagebox.showinfo("Alert", "Not verified ❌")
        refresh()


def refresh():
    global captcha_text
    captcha_text = str(randint(100000, 999999))
    image.write(captcha_text, "out.png")

    new_photo = PhotoImage(file="out.png")
    l1.config(image=new_photo)
    l1.image = new_photo  # IMPORTANT (prevent garbage collection)


root = Tk()
root.title("Captcha Generator")

photo = PhotoImage(file="out.png")

l1 = Label(root, image=photo)
l1.image = photo  # Prevent garbage collection

t1 = Text(root, height=2, width=20)
b1 = Button(root, text="Submit", command=verify)
b2 = Button(root, text="Refresh", command=refresh)

l1.pack(pady=10)
t1.pack(pady=5)
b1.pack(pady=5)
b2.pack(pady=5)

root.mainloop()
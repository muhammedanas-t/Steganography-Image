from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image
from cryptography.fernet import Fernet
import base64
import hashlib

# ------------------ ENCRYPTION FUNCTIONS ------------------

def generate_key(password):
    return base64.urlsafe_b64encode(
        hashlib.sha256(password.encode()).digest()
    )


def encrypt_message(message, password):
    key = generate_key(password)
    f = Fernet(key)
    return f.encrypt(message.encode()).decode()

def decrypt_message(encrypted_message, password):
    try:
        key = generate_key(password)
        f = Fernet(key)
        return f.decrypt(encrypted_message.encode()).decode()
    except:
        return None

# ------------------ STEGANOGRAPHY FUNCTIONS ------------------

def text_to_binary(text):
    return ''.join(format(ord(c), '08b') for c in text)

def binary_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)

def hide_message(image_path, message):
    img = Image.open(image_path)
    img = img.convert("RGB")
    pixels = img.load()

    password = password_entry.get()
    if password == "":
        messagebox.showerror("Error", "Password required!")
        return

    encrypted = encrypt_message(message, password)
    binary_message = text_to_binary(encrypted) + "1111111111111110"

    data_index = 0
    for y in range(img.height):
        for x in range(img.width):
            if data_index < len(binary_message):
                r, g, b = pixels[x, y]
                r = (r & ~1) | int(binary_message[data_index])
                pixels[x, y] = (r, g, b)
                data_index += 1

    save_path = filedialog.asksaveasfilename(defaultextension=".png")
    if save_path:
        img.save(save_path)
        messagebox.showinfo("Success", "Encrypted message hidden successfully!")

def extract_message(image_path):
    img = Image.open(image_path)
    pixels = img.load()
    binary_data = ""

    for y in range(img.height):
        for x in range(img.width):
            r, g, b = pixels[x, y]
            binary_data += str(r & 1)

            if binary_data.endswith("1111111111111110"):
                binary_data = binary_data[:-16]
                encrypted_text = binary_to_text(binary_data)

                password = password_entry.get()
                decrypted = decrypt_message(encrypted_text, password)

                if decrypted:
                    messagebox.showinfo("Hidden Message", decrypted)
                else:
                    messagebox.showerror("Error", "Wrong password!")
                return

    messagebox.showerror("Error", "No hidden message found")

# ------------------ GUI ------------------

def select_hide():
    img = filedialog.askopenfilename(filetypes=[("Images", "*.png *.bmp")])
    if img:
        msg = message_entry.get()
        if msg == "":
            messagebox.showerror("Error", "Enter a message")
        else:
            hide_message(img, msg)


def select_extract():
    img = filedialog.askopenfilename(filetypes=[("Images", "*.png *.bmp")])
    if img:
        extract_message(img)

root = Tk()
root.title("Steganography Tool (Encrypted)")
root.geometry("420x360")
root.resizable(False, False)

Label(root, text="Steganography Tool", font=("Arial", 16, "bold")).pack(pady=10)

Label(root, text="Secret Message").pack()
message_entry = Entry(root, width=45)
message_entry.pack(pady=5)

Label(root, text="Password").pack()
password_entry = Entry(root, width=45, show="*")
password_entry.pack(pady=5)

Button(root, text="Hide Encrypted Message", command=select_hide, width=30).pack(pady=10)
Button(root, text="Extract Message", command=select_extract, width=30).pack(pady=10)

Label(root, text="Project 13 | Encrypted Image Steganography", font=("Arial", 9)).pack(side=BOTTOM, pady=10)

root.mainloop()

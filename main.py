from customtkinter import *
import socket
import threading
from PIL import Image

SERVER_HOST = "6.tcp.eu.ngrok.io"
SERVER_PORT = 17522
sock = socket.socket()
def show_text(text):
    my_nick = nick_entry.get().strip() or "Гість"
    for line in text.split("\n"):
        if line.startwith(my_nick + ": "):
            nick_entry.after(0, show_message, line[len(my_nick) + 2:], True)
        else:
            nick_entry.after(0, show_message, line, False)
def listen_server():
    while True:
        data = sock.recv(1024)
        if not data:
            show_text("З'яднання закрито")
            break
        show_text(data.decode().strip())
def connect():
    try:
        sock.connect((SERVER_HOST, SERVER_PORT))
    except:
        show_text("Невдалося підклячитись. Перевір адресу")
        return
    nick = nick_entry.get().strip() or "Гість"
    sock.send((nick + "\n").encode())
    nick_entry.configure(state="disabled")
    connect_button.configure(state="disabled")
    threading.Thread(target=listen_server, daemon=True).start
def send_message(event=None):
    text = message_entry.get().strip()
    if text:
        sock.send((text + "\n").encode())
        message_entry.delete(0, "end")

set_appearance_mode("dark")

app = CTk()
app.geometry("480x560")
app.title("LogiTalk")
app.configure(fg_color="#090D1C")

top_frame = CTkFrame(app, fg_color="#111A30", corner_radius=15)
top_frame.pack(fill="x", padx=10, pady=10)

logo = Image.open("Arina_logo.png")
logo = logo.resize((65, 65))

logo_img = CTkImage(
    light_image=logo,
    dark_image=logo,
    size=(65, 65)
)

logo_label = CTkLabel(
    top_frame,
    image=logo_img,
    text=""
)
logo_label.pack(pady=5)

title = CTkLabel(
    top_frame,
    text="✦ LogiTalk ✦",
    font=("Arial", 26, "bold"),
    text_color="#00F5FF"
)
title.pack(pady=10)

nick_entry = CTkEntry(
    top_frame,
    placeholder_text="Ваше ім'я",
    border_color="#00F5FF",
    height=40,
    corner_radius=20
)
nick_entry.pack(fill="x", padx=10, pady=5)

btn = CTkButton(
    top_frame,
    text="Увійти",
    fg_color="#FF4FD8",
    hover_color="#C72FA7",
    text_color="white",
    height=40,
    corner_radius=20
)
btn.pack(pady=8)

chat_box = CTkTextbox(
    app,
    wrap="word",
    fg_color="#111A30",
    text_color="#00F5FF",
    corner_radius=15,
    border_color="#00AFC4",
    border_width=1
)
chat_box.pack(fill="both", expand=True, padx=10, pady=5)

bottom_frame = CTkFrame(app, fg_color="transparent")
bottom_frame.pack(fill="x", padx=10, pady=10)

message_entry = CTkEntry(
    bottom_frame,
    placeholder_text="Напиши повідомлення...",
    border_color="#FF4FD8"
)
message_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))


def send_message():
    message = message_entry.get()

    if message != "":
        chat_box.insert("end", message + "\n")
        message_entry.delete(0, "end")


message_entry.bind()
message_entry.bind("", send_message)

send_button = CTkButton(
    bottom_frame,
    text="➤",
    width=60,
    fg_color="#00AFC4",
    hover_color="#007F91",
    text_color="white",
    command=send_message
)
send_button.pack(side="right")

app.mainloop()    

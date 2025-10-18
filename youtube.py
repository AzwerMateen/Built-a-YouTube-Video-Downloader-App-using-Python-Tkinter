from pip._internal.commands import download
from pytubefix.request import stream
from tkinter import *
from tkinter import ttk, messagebox
from pytubefix import YouTube
import threading
from yout import quality_box, progress_function, fetch_details


def start_download():
    threading.Thread(target=download).start()
def download_video():
    link = url_entry.get().strip()
    if not link:
        messagebox.showerror("Error", "Please enter a video url")
        return
    choice = quality_box.current()
    if  choice == -1:
        messagebox.showerror("Error", "Please enter a quality choice")
        return
    try:
        yt = YouTube(link, on_progress_callback=progress_function)
        stream = stream_list[choice]
        progress_var.set(0)
        stream.download()
        messagebox.showinfo("Success", "Video downloaded")
    except Exception as e:
        messagebox.showerror("Error", f"Download failed: {e}")
def progress_function(stream, chunk, bytes_remaining):
    total = stream.filesize
    bytes_left = total - bytes_remaining
    percentage = int(bytes_left / total * 100)
    progress_var.set(percentage)
    root.update.idletasks()



root = Tk()
root.title("YouTube Video Downloader")
root.geometry("500x500")
root.resizable(width=0, height=0)
root.config(bg="black")

Label(root, text="YouTube Video Downloader",
      font=("Arial", 20, "bold"), fg="white", bg="black").pack(pady=20)

Label(root, text="Enter your URL", font=("Arial", 20, "bold"), fg="white", bg="black").pack(pady=10)
url_entry = Entry(root, width=50, font=("Arial", 12))
url_entry.pack(pady=5)

fetch_btn = Button(root, text="Fetch Details",command=fetch_details, bg="orange", fg="white", font=("Arial", 12, "bold"), relief=RAISED)
fetch_btn.pack(pady=20)

title_label = Label(root, text="", wraplength=400, bg="#121212", fg="white", font=("Arial", 10))
title_label.pack(pady=5)

Label(root, text="Select Quality", font=("Arial", 20, "bold"), fg="white", bg="black").pack(pady=5)
Quality_box = ttk.Combobox(root, width=50, font=("Arial", 10))
Quality_box.pack(pady=5)

download_btn = Button(root, text="🔽 Download Video",command=start_download, font=("Arial", 12, "bold"), relief=RAISED)
download_btn.pack(pady=15)

progress_var = IntVar()
progress_bar = ttk.Progressbar(root, length=400, variable=progress_var, maximum=100, mode="determinate")
progress_bar.pack(pady=15)

Label(root, text="Made by Azi", bg="black", fg="white", font=("Arial", 10)).pack(side=BOTTOM, pady=10)

root.mainloop()



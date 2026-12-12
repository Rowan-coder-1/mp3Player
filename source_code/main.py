import tkinter as tk
from pygame import mixer

playing = False

def toggle_button():
    global playing
    if playing:
        play_button.config(text="Play")
        playing = False
    else:
        play_button.config(text="Stop")
        playing = True

def close_app():
    root.destroy()
    mixer.quit()

root = tk.Tk()
root.title("MP3 Player")
root.geometry("400x575")
mixer.init()

play_button = tk.Button(root, text="Play", command=toggle_button)
play_button.pack()

root.mainloop()

close_app()

import os
from pygame import mixer
import tkinter as tk
import errors as error
import audio

is_playing = False

def toggle_button():
    global is_playing
    if is_playing:
        play_button.config(text="Play")
        is_playing = False
        audio.stop_audio()
    else:
        play_button.config(text="Stop")
        file = file_inserter.get()
        is_playing = True
        audio.validate_file(file)

def close_app():
    mixer.quit()


root = tk.Tk()
root.title("MP3 Player")
root.geometry("400x575")
mixer.init()

global play_button
play_button = tk.Button(root, text="Play", command=toggle_button)
play_button.pack()

file_inserter = tk.Entry(root)
file_inserter.pack()

root.mainloop()

close_app()

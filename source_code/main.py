import os
import tkinter as tk
import errors as error
from pygame import mixer

is_playing = False

volume = 0.7

is_playing_audio = False

played_file = 0

paused = False

def toggle_button():
    global is_playing
    if is_playing:
        play_button.config(text="Play")
        is_playing = False
        stop_audio()

    else:
        play_button.config(text="Stop")
        is_playing = True
        validate_file()

def close_app():
    root.destroy()
    mixer.quit()

def validate_file():
    file = file_inserter.get()
    
    if file == "" or file == " ":
        error.nameless_file()
        play_button.config(text="Play")
        return
    elif not os.path.exists(file):
        error.unexisting_file()
        play_button.config(text="Play")
        return
    else:
        play_audio(file)

def play_audio(file):
    if paused:
        mixer.unpause()
        return
    global is_playing_audio
    is_playing_audio = True
    global volume
    
    global played_file
    played_file = mixer.Sound(file)
    played_file.set_volume(volume)
    played_file.play()

def  stop_audio():
    global is_playing_audio
    if is_playing_audio:
        global paused
        paused = True
        mixer.pause()

root = tk.Tk()
root.title("MP3 Player")
root.geometry("400x575")
mixer.init()

play_button = tk.Button(root, text="Play", command=toggle_button)
play_button.pack()

file_inserter = tk.Entry(root)
file_inserter.pack()

root.mainloop()

close_app()

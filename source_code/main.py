from pygame import mixer
import tkinter as tk
import errors as error
import audio
import os

is_playing = False

has_file_changed = False

backup_file = ""

def validate_file(file):   
    global has_file_changed
    global backup_file
    if file == "" or file == " ":
        error.nameless_file()
        play_button.config(text="Play")
        return
    elif not os.path.exists(file):
        error.unexisting_file()
        play_button.config(text="Play")
        return
    elif not has_file_changed or file != backup_file:
        has_file_changed = False
        backup_file = file
        mixer.music.load(backup_file)
        mixer.music.play()
    else:
        audio.play_audio(file)


def toggle_button(event):
    global is_playing
    if is_playing:
        print("It's not playing music")
        play_button.config(text="Play")
        audio.pause_audio()
        is_playing = False
    else:
        print("it's playing music")
        play_button.config(text="Pause")
        file = file_inserter.get()

        validate_file(file)
        is_playing = True

def close_app():
    mixer.quit()


root = tk.Tk()
root.title("MP3 Player")
root.geometry("400x575")
mixer.init()

play_button = tk.Button(root, text="Play", command=lambda: toggle_button("<Return>"))
play_button.grid(column=0, row=0)

stop_music = tk.Button(root, text="Stop", command=audio.stop_all)
stop_music.grid(column=0, row=1)

file_inserter = tk.Entry(root)
file_inserter.grid(column=1, row=3)
file_inserter.bind("<Return>", toggle_button)

root.mainloop()

close_app()

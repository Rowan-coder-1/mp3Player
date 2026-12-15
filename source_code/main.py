from pygame import mixer
import tkinter as tk
import errors as error
import audio
import os

is_playing = False

has_file_changed = False

backup_file = ""

def validate_file(event):
    global backup_file
    file = file_inserter.get()
    if file == "" or file == " ":
        error.nameless_file()
        return
    elif not os.path.exists(file):
        error.unexisting_file()
    elif file != backup_file:
        backup_file = file
        mixer.music.load(backup_file)
        mixer.music.play()
    else:
        toggle_button(file)


def toggle_button(file):
    global is_playing
    if is_playing:
        play_button.config(text="Play")
        audio.pause_audio()
        is_playing = False
    else:
        play_button.config(text="Pause")
        audio.play_audio(file)
        is_playing = True
def close_app():
    mixer.quit()


root = tk.Tk()
root.title("MP3 Player")
root.geometry("400x575")
mixer.init()

play_button = tk.Button(root, text="Play", command=lambda: validate_file("<Return>"))
play_button.pack()

stop_music = tk.Button(root, text="Stop", command=audio.stop_all)
stop_music.pack()

file_inserter = tk.Entry(root)
file_inserter.pack()
file_inserter.bind("<Return>", validate_file)

list_of_files = tk.Listbox(root)
list_of_files.pack()

root.mainloop()

close_app()

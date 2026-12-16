import os
import tkinter as tk

from pygame import mixer

import audio
import errors as error
import system_management as sysman

is_playing = False

has_file_changed = False

backup_file = ""

def validate_file(event):
    global backup_file
    file = file_inserter.get()
    gotten_file_by_list = get_file_from_list("<<ListboxSelect>>")
    if gotten_file_by_list != "":
        print("Not a bug here")
        toggle_button(gotten_file_by_list)
        return
    elif file == "" or file == " ":
        error.nameless_file()
        return
    elif not os.path.exists(file):
        error.unexisting_file()
        return
    elif file != backup_file or gotten_file_by_list != backup_file:
        backup_file = file
        if file == "":
            backup_file = gotten_file_by_list
        play_button.config(text="Pause")
        mixer.music.load(backup_file)
        mixer.music.play()
        return
    else:
        gotten_file_by_list = ""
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

def get_file_from_list(event):
    selected_file = list_of_files.curselection()
    chosen = ""
    if selected_file:
        chosen = list_of_files.get(selected_file[0])
        return chosen
    else:
        return ""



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
avaliable_files = sysman.get_files()

for files in avaliable_files:
    list_of_files.insert(tk.END, files)

list_of_files.bind("<<ListboxSelect>>", get_file_from_list)
root.mainloop()

close_app()

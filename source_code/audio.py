from pygame import mixer
import os

is_playing = False

volume = 0.7

is_playing_audio = False

played_file = 0

paused = False


def validate_file(file):
    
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



from pygame import mixer
import errors as error

is_playing = False

volume = 0.7

is_playing_audio = False

paused = False

def play_audio(file):
    global is_playing_audio
    if paused:
        mixer.music.unpause()
        is_playing_audio = True
        return
    is_playing_audio = True

    mixer.music.load(file)
    mixer.music.play()

def  pause_audio():

    print("It shouldn't play anything")

    global paused
    is_playing_audio = False
    paused = True
    mixer.music.pause()

def stop_all():
    if not is_playing_audio:
        print("nothing to do")
        return

    mixer.music.stop()
    mixer.music.start()

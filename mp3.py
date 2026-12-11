#In this project you will be leveraging two libraries in Python to create a
#music player. You will need to download 3 mp3 files and Album Art into
#your python project.
#Then you will do the following
#-Create a playlist data structure to hold the song location, information and
#album art link.
#-Create a virtual environment and install the pillow and pygame libraries.
#-Allow the user to select a song from the playlist and play the song
#-Skip to another song
#-Show album art when a song loads
#EXTENSION
#Make new file copy code over
#Add tkinter GUI

import pygame
pygame.init()

music_list = [
    {
        'name': "ThroughPatchesofViolet.mp3",
        'art': ""
    },
    {
        'name': "GoneAngels.mp3",
        'art':""
    },
    {
        'name': "Compass.mp3",
        'art':""
    },
]

def musicplayer():
    song = input("Type 1-3 to play music")
    if song == 1:
        songname = "ThroughPatchesofViolet.mp3"
    if song == 2:
        songname = "GoneAngels.mp3"
    if song == 3:
        songname = "Compass.mp3"
    pygame.mixer.music.load(songname)
    pygame.mixer.music.set_volume(0.30)
    pygame.mixer.music.play(loops=0)
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    print("Song Complete!")
musicplayer()
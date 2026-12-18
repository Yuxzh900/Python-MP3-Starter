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
# song=1
# from PIL import Image
# with Image.open([song]["art"]) as im:
#     im.show()



import pygame
pygame.init()

musiclist = [
    {
        'name': "ThroughPatchesofViolet.mp3",
        'art': "TPOV.webp"
    },
    {
        'name': "GoneAngels.mp3",
        'art':"GA.webp"
    },
    {
        'name': "Compass.mp3",
        'art':"COMPASS.jpg"
    },
]



def musicplayer():
    while True:
        song = int(input("Type 1-3 to play music"))
        pygame.mixer.music.load(musiclist[song]["name"])
        # with Image.open("TPOV.webp") as im:
        #     im.show()
        pygame.mixer.music.set_volume(0.30)
        pygame.mixer.music.play(loops=0)
        act=input("action")
        if act == "pause":
            pygame.mixer.music.pause()
        if act == "unpause":
            pygame.mixer.music.unpause()
        if act == "rewind":
            pygame.mixer.music.rewind()
        if act == "stop":
            pygame.mixer.music.stop()
        if act == "skip":
            pygame.mixer.music.stop()
            if song > 1:
                song = 0
            else:
                song+=1
            pygame.mixer.music.play(loops=0)
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        print("Song Complete!")
musicplayer()
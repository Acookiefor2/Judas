import subprocess
import time # the time stone
from pathlib import Path
from see import person_here

PHOTO = Path(__file__).parent / "test" / "now.jpg"
GONE_AFTER = 20 # hwpo much sec of not seeing before asking where i am
LOOK_EVERY = 3 # self explantory secs between photos

def take_photo():
    subprocess.run(["termux-camera-photo", "-c", "0", str(PHOTO)], check=True)

def say(line):
    print(line)
    subprocess.run(["termux-tts-speak", line], check=True)

PHOTO.parent.mkdir(exist_ok=True)
state = "GONE" #gone for milk brb
last_seen = None #this comment is in memory of the model being defeated by a leopard blanket
sightings = 0

print("Judas has awoken")

while True:
    take_photo()
    if PHOTO.stat().st_size == 0: # apparenly my locked phone cant take photos
        print("I have been blinded")
        time.sleep(LOOK_EVERY)
        continue
    now = time.monotonic()
    seen = person_here(PHOTO)
    PHOTO.unlink() # he looks, he doesnt keep
    print(state, "person" if seen else "nobody")

    if seen: # i legit popped 2 monsters while writing ts and havent slept good luck understanding what this code means
        sightings += 1 # because 2 rooks better then 1 rook
        if state == "GONE" and sightings >= 2:
            state = "IN_BED"
            if last_seen is None:
                say("i can see you")
            else:
                away = now - last_seen
                say(f"you were gone for {away:.0f} seconds")
        if state == "IN_BED":
            last_seen = now

    else:
        sightings = 0
        if state == "IN_BED" and now - last_seen > GONE_AFTER:
            state = "GONE"
            say("where are you?")

        time.sleep(LOOK_EVERY)
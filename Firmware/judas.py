import time # the time stone

state = "IN_BED"
left_at = "None"

while True:
    event = input("> ").strip().lower()

    if state == "IN_BED" and event == "up":
        state = "AWAKE"
    elif state == "AWAKE" and event == "gone":
        state = "GONE" # gone for milk
        left_at = time.time()

    print(state)

from machine import Pin, I2C
import ssd1306
import time

d =ssd1306.SSD1306_I2C(128, 64, I2C(0, scl=Pin(22), sda=Pin(21)))

def draw(h):
    d.fill(0)
    d.ellipse(64, 32, 36, h, 1, True)
    if h >= 10:
        pupil_h = min(14, max(2, h - 6))
        d.ellipse(64, 32, 12, pupil_h, 0, True)
    d.show()

while True:
    draw(22)
    time.sleep(2.5)
    for h in (22, 12, 2, 12, 22):
        draw(h)
        time.sleep(0.03)
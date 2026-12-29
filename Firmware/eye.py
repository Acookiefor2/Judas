from machine import Pin, I2C
import ssd1306
import time

d =ssd1306.SSD1306_I2C(128, 64, I2C(0, scl=Pin(22), sda=Pin(21)))

d.fill(0)
d.ellipse(64, 32, 36, 22, 1, True)
d.ellipse(64, 32, 12, 14, 0, True)
d.show()
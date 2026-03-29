from machine import Pin, SoftI2C
import ssd1306

i2c = SoftI2C(scl=Pin(5), sda=Pin(4))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

oled.fill(1)
oled.text("Hi", 0, 5, 0)
oled.text("I'm ABC", 0, 30,0)
oled.show()
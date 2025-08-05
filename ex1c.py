from picozero import LED
from time import sleep
red_led=LED(15)
while True:
     
    red_led.off()
    sleep(4)
    red_led.on()
    sleep(3)
    red_led.off()
    sleep(1)
    red_led.on()
    sleep(7)
    red_led.off()

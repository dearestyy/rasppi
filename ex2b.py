from picozero import LED
from time import sleep
red_led=LED(15)
yellow_led=LED(14)
green_led=LED(13)

def trafficlight():
    
    green_led.on()
    sleep(10)
    green_led.off()
    yellow_led.on()
    sleep(5)
    yellow_led.off()
    red_led.on()
    sleep(10)
    red_led.off()
    
while True:
    trafficlight()
    
    

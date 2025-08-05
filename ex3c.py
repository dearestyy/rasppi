from picozero import LED, Buzzer, Button
from time import sleep
red_led=LED(15)
green_led=LED(14)
buzzer=Buzzer(12)
button=Button(13)

def greenman():
    
    red_led.on()
    green_led.off()
    sleep(10)
    red_led.off()
    green_led.on()
    sleep(10)
    green_led.off()
    red_led.on()
    

while True:
    greenman()
    
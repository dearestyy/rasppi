from picozero import LED, Buzzer, Button
from time import sleep
from machine import Pin
import tm1637

red_led=LED(15)
green_led=LED(14)
buzzer=Buzzer(12)
button=Button(13)
tm=tm1637.TM1637(clk=Pin(19), dio=Pin(18))
antispam_led=LED(11)
antispam_led.off()

red_led.on()
green_led.off()


def countdown():
    for x in range(10,-1,-1):
        tm.number(x)
        green_led.on()
        buzzer.on()
        sleep(1)
        green_led.off()
        buzzer.off()
        sleep(1)
        
def check():
    if antispam_led.on():
        pass
    else:
        antispam_led.on()
        greenman()
        
def greenman():
    sleep(10)
    red_led.off()
    green_led.on()
    sleep(10)
    countdown()
    green_led.off()
    red_led.on()
    antispam_led.off()
    
    

button.when_pressed= check

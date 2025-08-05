from picozero import LED, Buzzer, Button
from time import sleep
from machine import Pin
import tm1637

tred_led=LED(15)
tgreen_led=LED(14)
buzzer=Buzzer(12)
button=Button(13)
pred_led=LED(9)
pyellow_led=LED(8)
pgreen_led=LED(7)

tm=tm1637.TM1637(clk=Pin(19), dio=Pin(18))
antispam_led=LED(11)
antispam_led.off()

tred_led.on()
tgreen_led.off()

tm.show(" " * 4)

def countdown():
    for x in range(10,-1,-1):
        tm.number(x)
        tgreen_led.on()
        buzzer.on()
        sleep(0.5)
        tgreen_led.off()
        buzzer.off()
        sleep(0.5)
        
def check():
    if antispam_led.on():
        pass
    else:
        antispam_led.on()
        greenman()
        
def greenman():
    sleep(10)
    tred_led.off()
    tgreen_led.on()
    sleep(10)
    countdown()
    tgreen_led.off()
    tred_led.on()
    antispam_led.off()

button.when_pressed= check

def traffic():
    pred_led.on()
    pgreen_led.off()
    pyellow_led.off()
    tgreen_led.off()
    sleep(15)
    
    
    
    
    
    
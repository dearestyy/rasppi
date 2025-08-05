from picozero import LED, Buzzer, Button
from time import sleep
from machine import Pin
import tm1637

pred_led=LED(15)
pgreen_led=LED(14)
buzzer=Buzzer(12)
button=Button(13)
tred_led=LED(9)
tyellow_led=LED(8)
tgreen_led=LED(7)

tm=tm1637.TM1637(clk=Pin(19), dio=Pin(18))
antispam_led=LED(11)
antispam_led.off()

def countdown():
    for x in range(10,-1,-1):
        tm.number(x)
        pgreen_led.on()
        buzzer.on()
        sleep(0.5)
        pgreen_led.off()
        buzzer.off()
        sleep(0.5)
tm.show("STOP") 
sleep(3)
tm.show(" " " 4)
        
def check():
    if antispam_led.on():
        pass
    else:
        antispam_led.on()
        greenman()
        
def pon():
    pred_led.off()
    pgreen_led.on()
def ton():
    tred_led.on()
    tgreen_led.off()
    tyellow_led.off()
def slowdown():
    tred_led.off()
    tgreen_led.off()
    tyellow_led.on()
    pred_led.on()
    pgreen_led.off()
    
    
def greenman():
    sleep(3)
    slowdown()
    sleep(5)
    ton()
    pon()
    sleep(5)
    countdown()
    pgreen_led.off()
    pred_led.on()
    tred_led.off()
    tgreen_led.on()
    tyellow_led.off()
    antispam_led.off()

button.when_pressed= check

def traffic():
    pred_led.on()
    pgreen_led.off()
    tred_led.off()
    tgreen_led.on()
    tyellow_led.off()
    button.when_pressed= check
    pgreen_led.off()
    pred_led.on()
    antispam_led.off()
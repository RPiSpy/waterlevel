#-----------------------------------------------------------------------------#
# Water Tank Level Monitor
#
# Micropython code for Raspberry Pi Pico w
#
# File     : main.py
# Source   : https://github.com/RPiSpy/waterlevel
#
# Desc     : Read water level sensors and sound a buzzer to
#            provide an audible indication of how much water
#            is in a caravan tank.
# Hardware : Pi Pico or Pi Pico W
#            Buzzer (passive type with "+" pin)
#            Water level sensors
# Software : n/a
#
# Author   : Matt Hawkins
# Website  : https://www.raspberrypi-spy.co.uk/
#-----------------------------------------------------------------------------#

import time
from machine import Pin,PWM

# Function to sound buzzer with a duration and delay
def makesound(tone,duration,delay):
    buzzer.duty_u16(tone)
    time.sleep(duration)
    buzzer.duty_u16(0)
    time.sleep(delay)

# Setup Buzzer on Pin 21
buzzer = PWM(Pin(16))

# Set frequency
buzzer.freq(500)

# Setup LEDs
ledr1 = Pin(21, Pin.OUT) # Red
leda1 = Pin(20, Pin.OUT) # Amber 1
leda2 = Pin(17, Pin.OUT) # Amber 2
ledg1 = Pin(18, Pin.OUT) # Green 1
ledg2 = Pin(19, Pin.OUT) # Green 2

# Setup level sensors
level1 = Pin(2, Pin.IN) # Bottom of tank
level2 = Pin(3, Pin.IN) # Middle of tank
level3 = Pin(4, Pin.IN) # Top of tank

# Set all LEDs off
ledr1.off()
leda1.off()
leda2.off()
ledg1.off()
ledg2.off()

while True:
    level1val = not(level1.value())
    level2val = not(level2.value())
    level3val = not(level3.value())

    print("Sensor 1:", level1val, "Sensor 2:", level2val, "Sensor 3:", level3val)

    # Check status of level sensors
    if (level3val):
        print("Tank level High")
        ledr1.on()
        leda1.on()
        leda2.on()
        ledg1.on()
        ledg2.on()
        makesound(10000,0.2,0.2)
        makesound(10000,0.2,0.2)
        makesound(10000,0.2,0.2)

    elif (level2val):
        print("Tank level medium")
        ledr1.on()
        leda1.on()
        leda2.on()
        ledg1.on()
        ledg2.off()
        makesound(10000,0.2,0.2)
        makesound(10000,0.2,0.2)
    elif (level1val):
        print("Tank Level low")
        ledr1.on()
        leda1.on()
        leda2.on()
        ledg1.off()
        ledg2.off()
        makesound(20000,0.2,0.2)
        makesound(20000,0.2,0.2)
        makesound(20000,0.2,0.2)
        makesound(20000,0.2,0.2)
    else:
        print("Tank empty")
        ledr1.on()
        leda1.off()
        leda2.off()
        ledg1.off()
        ledg2.off()
        makesound(10000,0.2,0.2)

    time.sleep(3)

#-----------------------------------------------------------------------------#
#    ___  ___  _ ____          
#   / _ \/ _ \(_) __/__  __ __ 
#  / , _/ ___/ /\ \/ _ \/ // / 
# /_/|_/_/  /_/___/ .__/\_, /  
#                /_/   /___/   
#
# Water Tank Level Monitoring System
#
# Micropython code for Raspberry Pi Pico w
#
# File     : main.py
# Source   : https://github.com/RPiSpy/waterlevel
#
# Desc     : Read water level sensors and sound a buzzer to
#            provide an audible indication of how much water
#            is in a caravan tank.
#
# Hardware : Pi Pico or Pi Pico W
#            Buzzer (passive type with "+" pin)
#            Water level sensors
#
# Software : main.py and config.py should be copied to Pi Pico
#
# Author   : Matt Hawkins
# Date     : 20/05/2026
# Website  : https://www.raspberrypi-spy.co.uk/
#-----------------------------------------------------------------------------#

import time
from machine import Pin,PWM,ADC

import config as c

# Function to sound buzzer with a duration and delay
def makesound(tone,duration,delay):
    buzzer.duty_u16(tone)
    time.sleep(duration)
    buzzer.duty_u16(0)
    time.sleep(delay)

def getCellVoltage():
    reading = adc_value.read_u16()
    voltage=(reading/65535)*3.3
    battery_voltage=voltage*(14.7/4.7)
    cell_voltage=round((battery_voltage/3),2)
    return cell_voltage
    
# Setup Buzzer on Pin 21
buzzer = PWM(Pin(16))

# Set frequency
buzzer.freq(c.BUZZER_FREQ)

# Setup LEDs
ledr1 = Pin(19, Pin.OUT) # Red
leda1 = Pin(18, Pin.OUT) # Amber 1
leda2 = Pin(17, Pin.OUT) # Amber 2
ledg1 = Pin(20, Pin.OUT) # Green 1
ledg2 = Pin(21, Pin.OUT) # Green 2

# Setup level sensors
level1 = Pin(2, Pin.IN) # Bottom of tank
level2 = Pin(3, Pin.IN)
level3 = Pin(4, Pin.IN)
level4 = Pin(5, Pin.IN) # Top of tank

# Setup ADC
adc_value = machine.ADC(26)

# Set all LEDs off
ledr1.on()
leda1.on()
leda2.on()
ledg1.on()
ledg2.on()

# Check voltage level of AAA cells
cell_voltage=getCellVoltage()     
if cell_voltage<c.CELL_TRIGGER_VOLTAGE:
    makesound(2000,0.5,0.5)
    makesound(5000,0.5,0.5)
    makesound(2000,0.5,0.5)
    makesound(5000,0.5,0.5)
    makesound(2000,0.5,0.5)
else:
    makesound(30000,2,2)    
    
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
    level4val = not(level4.value())
    
    print("1 [", level1val, "]", " 2 [", level2val, "]" ,"3 [", level3val, "]" ,"4 [", level4val, "]")

    # Check status of level sensors
    if (level4val):
        print("Tank level Full")

        ledr1.off()
        leda1.on()
        leda2.on()
        ledg1.on()
        ledg2.on()

        if (not(level3val) or not(level2val) or not(level1val)):
            print("WARNING: Lvl4 active but Lvl3, Lvl2 or Lvl1 not active!")
            ledr1.on()

        makesound(10000,0.2,c.SOUND_DELAY)
        makesound(10000,0.2,c.SOUND_DELAY)
        makesound(10000,0.2,c.SOUND_DELAY)
        makesound(10000,0.2,c.SOUND_DELAY)

    elif (level3val):
        print("Tank level High")

        ledr1.off()
        leda1.on()
        leda2.on()
        ledg1.on()
        ledg2.off()

        if (not(level2val) or not(level1val)):
            print("WARNING: Lvl3 active but Lvl1 or Lvl2 not active!")
            ledr1.on()

        makesound(10000,0.2,c.SOUND_DELAY)
        makesound(10000,0.2,c.SOUND_DELAY)
        makesound(10000,0.2,c.SOUND_DELAY)

    elif (level2val):
        print("Tank level medium")

        ledr1.off()
        leda1.on()
        leda2.on()
        ledg1.off()
        ledg2.off()

        if (not(level1val)):
            print("WARNING: Lvl2 active but Lvl1 not active!")
            ledr1.on()

        makesound(10000,0.2,c.SOUND_DELAY)
        makesound(10000,0.2,c.SOUND_DELAY)

    elif (level1val):
        print("Tank Level low")

        ledr1.off()
        leda1.on()
        leda2.off()
        ledg1.off()
        ledg2.off()

        makesound(10000,0.2,c.SOUND_DELAY)

    else:
        print("Tank empty")

        ledr1.on()
        leda1.off()
        leda2.off()
        ledg1.off()
        ledg2.off()

        makesound(20000,0.8,c.SOUND_DELAY)

    time.sleep(c.LOOP_DELAY)

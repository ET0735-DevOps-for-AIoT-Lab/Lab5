#!/usr/bin/env python3
"""
BLOCKING EXAMPLE - THE PROBLEM

The LED blinks but the main program freezes!
The "Still running..." messages will NEVER appear.
"""

import sys
sys.path.append('./src/hal')
from hal import hal_led as led
from time import sleep

def led_blink():
    """Infinite loop that BLOCKS everything...loops forever"""
    while True:
        led.set_output(24, 1)  # LED ON
        sleep(0.5)
        led.set_output(24, 0)  # LED OFF
        sleep(0.5)

def main():
    led.init()
    print("BLOCKING EXAMPLE - Starting LED blink...\n")

    led_blink()  # STUCK HERE FOREVER!

    # Code below NEVER executes, bruh. 
    counter = 0
    while True:
        sleep(5)
        counter += 1
        print(f"Still running... {counter}")  # This will NEVER print!

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
THREADING EXAMPLE - THE SOLUTION

The LED blinks in a background thread while the main program continues!
The "Still running..." messages will appear every 5 seconds.
"""

import sys
sys.path.append('./src/hal')
from hal import hal_led as led
from time import sleep
from threading import Thread

def led_blink():
    """Same infinite loop, but now runs in a background thread"""
    while True:
        led.set_output(24, 1)  # LED ON
        sleep(0.5)
        led.set_output(24, 0)  # LED OFF
        sleep(0.5)

def main():
    led.init()
    print("THREADING EXAMPLE - Starting LED in background thread...\n")

    # Create and start thread - returns immediately!
    led_thread = Thread(target=led_blink, daemon=True)
    led_thread.start()

    # Main program continues while LED blinks in background
    counter = 0
    while True:
        sleep(5)
        counter += 1
        print(f"Still running... {counter}")  # This WILL print!

if __name__ == "__main__":
    main()

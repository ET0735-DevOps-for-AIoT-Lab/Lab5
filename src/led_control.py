from hal import hal_led as led
from threading import Thread
from time import sleep

from hal import hal_keypad as keypad

# Global variable to control LED blink rate
# Initialize at module level (not inside functions)
delay = 0

def led_thread():
    global delay  # Declare we're using the global variable
    while(True):
        if delay != 0:
            led.set_output(20,1)
            sleep(delay)
            led.set_output(20, 0)
            sleep(delay)
        else:
            led.set_output(20, 0)  # Ensure LED is OFF when delay is 0
            sleep(0.1)  # Small sleep to avoid busy-waiting

def led_control_init():
    led.init()
    t1 = Thread(target=led_thread, daemon=True)
    t1.start()
    # Initial LED is OFF (REQ-01) - delay is already 0 
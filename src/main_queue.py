from threading import Thread
from queue import Queue
import led_control
from hal import hal_keypad as keypad
from hal import hal_lcd as LCD

# Alternate solution: poll keys from a Queue instead of using a callback.
# The HAL still requires keypad.init() for GPIO setup, but we pass
# Queue.put as the "callback" so every keypress is enqueued. The main
# loop then calls key_queue.get() to read keys synchronously.

key_queue = Queue()

def main():
    lcd = LCD.lcd()
    lcd.lcd_clear()
    lcd.lcd_display_string("LED Control", 1)
    lcd.lcd_display_string("0:Off 1:Blink", 2)

    led_control.led_control_init()

    keypad.init(key_queue.put)
    Thread(target=keypad.get_key, daemon=True).start()

    while True:
        key = key_queue.get()
        print(f"Key pressed: '{key}' Type: {type(key)}")

        if key == 1:
            led_control.delay = 1
            lcd.lcd_clear()
            lcd.lcd_display_string("LED Control", 1)
            lcd.lcd_display_string("Blink LED", 2)
        elif key == 0:
            led_control.delay = 0
            lcd.lcd_clear()
            lcd.lcd_display_string("LED Control", 1)
            lcd.lcd_display_string("OFF LED", 2)


if __name__ == "__main__":
    main()

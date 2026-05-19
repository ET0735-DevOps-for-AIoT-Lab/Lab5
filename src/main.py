from threading import Thread
import led_control
from hal import hal
from hal import hal_keypad as keypad
from hal import hal_lcd as LCD

# Global LCD object
lcd = None

#Call back function invoked when any key on keypad is pressed
def key_pressed(key):
    global lcd
    print(f"Key pressed: '{key}' Type: {type(key)}")

    if key == 1:
        led_control.delay = 1  # Blink every 1 second
        lcd.lcd_clear()
        lcd.lcd_display_string("LED Control", 1)
        lcd.lcd_display_string("Blink LED", 2)
    elif key == 0:
        led_control.delay = 0  # Turn OFF LED
        lcd.lcd_clear()
        lcd.lcd_display_string("LED Control", 1)
        lcd.lcd_display_string("OFF LED", 2)

def main():
    global lcd

    # Initialize LCD
    lcd = LCD.lcd()
    lcd.lcd_clear()

    # Display initial screen (REQ-01)
    lcd.lcd_display_string("LED Control", 1)
    lcd.lcd_display_string("0:Off 1:Blink", 2)

    # Initialize the HAL LED driver and start the LED control thread
    led_control.led_control_init()

    # Initialize the HAL keypad driver
    keypad.init(key_pressed)

    # Start the keypad scanning thread
    keypad_thread = Thread(target=keypad.get_key, daemon=True)
    keypad_thread.start()

    # Keep main thread alive
    keypad_thread.join()


# Main entry point
if __name__ == "__main__":
    main()

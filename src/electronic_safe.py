from hal import hal_lcd as LCD
from hal import hal_keypad as keypad
from hal import hal_buzzer as buzzer
from threading import Thread

# Configuration
CORRECT_PIN = [1, 2, 3, 4]  # Change this to your desired PIN
MAX_ATTEMPTS = 3

# Global variables
entered_pin = []
wrong_attempts = 0
safe_disabled = False
lcd = None

def display_pin_entry():
    """Display the current PIN entry with asterisks"""
    lcd.lcd_clear()
    lcd.lcd_display_string("Safe Lock", 1)

    # Create string with asterisks
    pin_display = "Enter PIN: " + "*" * len(entered_pin)
    lcd.lcd_display_string(pin_display, 2)

def check_pin():
    """Check if entered PIN is correct"""
    global wrong_attempts, safe_disabled, entered_pin

    if entered_pin == CORRECT_PIN:
        # Correct PIN - Unlock safe
        lcd.lcd_clear()
        lcd.lcd_display_string("Safe Unlocked", 1)
        lcd.lcd_display_string("", 2)
        entered_pin = []
        wrong_attempts = 0

    else:
        # Wrong PIN
        wrong_attempts += 1

        if wrong_attempts >= MAX_ATTEMPTS:
            # Too many wrong attempts - Disable safe
            safe_disabled = True
            lcd.lcd_clear()
            lcd.lcd_display_string("Safe Disabled", 1)
            lcd.lcd_display_string("", 2)
        else:
            # Show wrong PIN message and sound buzzer
            lcd.lcd_clear()
            lcd.lcd_display_string("Wrong PIN", 1)
            lcd.lcd_display_string("", 2)
            buzzer.turn_on_with_timer(1)  # Buzzer for 1 second

            # Reset for next attempt
            entered_pin = []
            display_pin_entry()

def key_pressed(key):
    """Callback function when a key is pressed"""
    global entered_pin

    # Ignore input if safe is disabled
    if safe_disabled:
        return

    # Only accept numeric keys (0-9)
    if isinstance(key, int) and 0 <= key <= 9:
        entered_pin.append(key)
        display_pin_entry()

        # Check PIN after 4 digits entered
        if len(entered_pin) == 4:
            check_pin()

def main():
    global lcd

    # Initialize hardware
    lcd = LCD.lcd()
    lcd.lcd_clear()
    buzzer.init()

    # Display initial screen
    display_pin_entry()

    # Initialize keypad with callback
    keypad.init(key_pressed)

    # Start keypad scanning thread
    keypad_thread = Thread(target=keypad.get_key)
    keypad_thread.start()

    print("Electronic Safe Started")
    print(f"Correct PIN: {CORRECT_PIN}")
    print("Press Ctrl+C to exit")

    # Keep main thread alive
    try:
        keypad_thread.join()
    except KeyboardInterrupt:
        print("\nElectronic Safe stopped")

if __name__ == "__main__":
    main()

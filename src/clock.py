from hal import hal_lcd as LCD
import time
from threading import Thread

# Global flag to control colon blinking
show_colons = True

def clock_thread():
    """Thread that continuously updates the LCD with current time/date"""
    global show_colons

    lcd = LCD.lcd()
    lcd.lcd_clear()

    while True:
        # Get current time
        local_time = time.localtime()

        # Choose separator based on blink state
        separator = ":" if show_colons else " "

        # Format time string with blinking colons
        time_string = time.strftime(f"%H{separator}%M{separator}%S", local_time)

        # Format date string with blinking colons
        date_string = time.strftime(f"%d{separator}%m{separator}%Y", local_time)

        # Display on LCD
        lcd.lcd_display_string(time_string, 1)
        lcd.lcd_display_string(date_string, 2)

        # Toggle colon visibility for next iteration
        show_colons = not show_colons

        # Wait 1 second before next update
        time.sleep(1)

def main():
    print("Clock application started")
    print("Press Ctrl+C to exit")

    # Start clock thread
    clock = Thread(target=clock_thread)
    clock.daemon = True  # Allow program to exit when main thread exits
    clock.start()

    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClock stopped")

if __name__ == "__main__":
    main()

from hal import hal_adc as adc
from hal import hal_servo as servo
from time import sleep

def main():
    # Initialize ADC and Servo
    adc.init()
    servo.init()

    print("ADC Servo Controller Started")
    print("Turn the potentiometer to control servo position")

    while True:
        # Read potentiometer value from ADC channel 1
        adc_value = adc.get_adc_value(1)

        # Map ADC value (0-1023) to servo position (180-0 degrees)
        # Formula from Figure 3: inverse linear relationship
        servo_position = int(180 - (adc_value * 180 / 1023))

        # Ensure position is within valid range
        if servo_position < 0:
            servo_position = 0
        elif servo_position > 180:
            servo_position = 180

        # Set servo position
        servo.set_servo_position(servo_position)

        # Print for debugging
        print(f"ADC: {adc_value:4d} -> Servo: {servo_position:3d} degrees")

        # Small delay before next reading
        sleep(0.1)

if __name__ == "__main__":
    main()

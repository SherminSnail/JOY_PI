import RPi.GPIO as GPIO
import time
from luma.core.interface.serial import spi, noop
from luma.core.render import canvas
from luma.led_matrix.device import max7219

# 1. Set up GPIO mode and pins
GPIO.setmode(GPIO.BCM)
PIN_VIBRATION = 27
GPIO.setup(PIN_VIBRATION, GPIO.OUT)

# Ensure the motor is off to start
GPIO.output(PIN_VIBRATION, GPIO.LOW)

# 2. Setup SPI and the LED Matrix
# CHANGED: block_orientation is now 90 to flip the text right-side up
# (Note: if you changed device=0 to device=1 in the last step to make it work, do it here too!)
serial = spi(port=0, device=1, gpio=noop())
device = max7219(serial, cascaded=1, block_orientation=90)

print("Starting 10-second countdown...")

try:
    # 3. The Countdown Loop (from 10 down to 0)
    for i in range(10, -1, -1):
        with canvas(device) as draw:
            # If the number is 10 (two digits), start drawing at the far left edge (X=0)
            # If it is a single digit (9-0), shift it to the right (X=2) to center it
            x_position = 0 if i == 10 else 2

            draw.text((x_position, 0), str(i), fill="white")

        print(f"Time remaining: {i}")
        time.sleep(1)  # Wait for 1 second

    # 4. Countdown finished - trigger the motor
    print("Countdown finished! Activating vibration motor for 5 seconds...")

    # Clear the matrix so it's blank while vibrating
    device.clear()

    # Turn motor ON
    GPIO.output(PIN_VIBRATION, GPIO.HIGH)

    # Keep it on for 5 seconds
    time.sleep(5)

    # Turn motor OFF
    GPIO.output(PIN_VIBRATION, GPIO.LOW)
    print("Sequence complete.")

except KeyboardInterrupt:
    print("\nProgram stopped by user early.")
finally:
    # 5. Always clean up so the motor doesn't get stuck ON if the script crashes
    GPIO.output(PIN_VIBRATION, GPIO.LOW)
    device.clear()
    GPIO.cleanup()
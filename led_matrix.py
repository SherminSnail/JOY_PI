import RPi.GPIO as GPIO
import time
from luma.core.interface.serial import spi, noop
from luma.core.render import canvas
from luma.led_matrix.device import max7219

# 1. Set up GPIO mode
GPIO.setmode(GPIO.BCM)

# 2. Define Pins
PIN_VIBRATION = 27  # Vibration Motor
PIN_TRIGGER = 16  # Ultrasonic Trigger
PIN_ECHO = 12  # Ultrasonic Echo

# 3. Setup GPIO pins
GPIO.setup(PIN_VIBRATION, GPIO.OUT)
GPIO.setup(PIN_TRIGGER, GPIO.OUT)
GPIO.setup(PIN_ECHO, GPIO.IN)

# Ensure outputs are off to start
GPIO.output(PIN_VIBRATION, GPIO.LOW)
GPIO.output(PIN_TRIGGER, GPIO.LOW)

# 4. Setup SPI and the LED Matrix
# The Joy-Pi matrix is typically wired to SPI port 0, device 0
serial = spi(port=0, device=0, gpio=noop())
# Note: block_orientation might need tweaking (0, 90, -90) depending on
# how you are looking at the Joy-Pi case. -90 is standard for reading left-to-right.
device = max7219(serial, cascaded=1, block_orientation=-90)


def get_distance():
    """Triggers the ultrasonic sensor and returns the distance in cm."""
    GPIO.output(PIN_TRIGGER, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(PIN_TRIGGER, GPIO.LOW)

    timeout_start = time.time()
    while GPIO.input(PIN_ECHO) == 0:
        t1 = time.time()
        if t1 - timeout_start > 0.1:
            return 999

    timeout_start = time.time()
    while GPIO.input(PIN_ECHO) == 1:
        t2 = time.time()
        if t2 - timeout_start > 0.1:
            return 999

    pulse_duration = t2 - t1
    distance_cm = (pulse_duration * 1000000) / 58
    return distance_cm


def update_matrix(letter):
    """Draws a single letter on the 8x8 matrix."""
    with canvas(device) as draw:
        # Drawing text at coordinates (1, 0).
        # You can adjust this if the letter looks off-center.
        draw.text((1, 0), letter, fill="white")


print("System ready. Monitoring distance...")
time.sleep(1)  # Let the ultrasonic sensor settle

# Track what is currently on the screen to prevent flickering
current_display = None

try:
    while True:
        dist = get_distance()

        # Check if the object is closer than 5 cm
        if 0 < dist < 5.0:
            GPIO.output(PIN_VIBRATION, GPIO.HIGH)

            # Only update the matrix if it's not already showing 'A'
            if current_display != 'A':
                update_matrix('A')
                current_display = 'A'
                print(f"Warning! Object at {dist:.2f} cm. Matrix: A")

        else:
            GPIO.output(PIN_VIBRATION, GPIO.LOW)

            # Only update the matrix if it's not already showing 'S'
            if current_display != 'S':
                update_matrix('S')
                current_display = 'S'
                print("Distance clear. Matrix: S")

        # Standard 100ms delay between ultrasonic pings
        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nProgram stopped by user.")
finally:
    # Clean up GPIO and clear the LED matrix
    GPIO.output(PIN_VIBRATION, GPIO.LOW)
    GPIO.cleanup()
    device.clear()
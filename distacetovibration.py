import RPi.GPIO as GPIO
import time

# 1. Set up GPIO mode
GPIO.setmode(GPIO.BCM)

# 2. Define Pins
PIN_VIBRATION = 27  # Vibration Motor
PIN_TRIGGER = 16  # Ultrasonic Trigger
PIN_ECHO = 12  # Ultrasonic Echo

# 3. Setup pins as Input or Output
GPIO.setup(PIN_VIBRATION, GPIO.OUT)
GPIO.setup(PIN_TRIGGER, GPIO.OUT)
GPIO.setup(PIN_ECHO, GPIO.IN)

# Ensure outputs are off to start
GPIO.output(PIN_VIBRATION, GPIO.LOW)
GPIO.output(PIN_TRIGGER, GPIO.LOW)


def get_distance():
    """Triggers the ultrasonic sensor and returns the distance in cm."""
    # Send 10us pulse to Trigger
    GPIO.output(PIN_TRIGGER, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(PIN_TRIGGER, GPIO.LOW)

    # Record start time (t1) when Echo goes HIGH
    # Added a small safety timeout to prevent infinite loops if the sensor glitches
    timeout_start = time.time()
    while GPIO.input(PIN_ECHO) == 0:
        t1 = time.time()
        if t1 - timeout_start > 0.1:
            return 999  # Return a safe, large number if sensor times out

    # Record end time (t2) when Echo goes LOW
    timeout_start = time.time()
    while GPIO.input(PIN_ECHO) == 1:
        t2 = time.time()
        if t2 - timeout_start > 0.1:
            return 999

    # Calculate distance using your formula
    pulse_duration = t2 - t1
    distance_cm = (pulse_duration * 1000000) / 58
    return distance_cm


print("Proximity system ready. Monitoring distance...")
time.sleep(1)  # Let the ultrasonic sensor settle

try:
    while True:
        # Get the current distance
        dist = get_distance()

        # Check if the object is closer than 5 cm
        # (We also check if dist > 0 to filter out occasional bad sensor reads)
        if 5 < dist > 0:
            GPIO.output(PIN_VIBRATION, GPIO.HIGH)
            print(f"Warning! Object at {dist:.2f} cm. Vibration ON.")
        else:
            GPIO.output(PIN_VIBRATION, GPIO.LOW)
            # Only print occasionally to keep the console clean when nothing is happening
            # print(f"Distance: {dist:.2f} cm")

        # Wait 100ms before taking the next measurement
        # This is required to prevent the ultrasonic pulses from overlapping in the air
        time.sleep(0.1)

except KeyboardInterrupt:
    # Graceful exit if you stop the script in PyCharm
    print("\nProgram stopped by user.")
finally:
    # Always clean up the GPIO pins
    GPIO.output(PIN_VIBRATION, GPIO.LOW)
    GPIO.cleanup()
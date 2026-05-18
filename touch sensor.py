import RPi.GPIO as GPIO
import time

# 1. Set up GPIO mode
GPIO.setmode(GPIO.BCM)

# 2. Define Pins
PIN_TOUCH = 17  # Touch Sensor
PIN_VIBRATION = 27  # Vibration Motor
PIN_TRIGGER = 16  # Ultrasonic Trigger
PIN_ECHO = 12  # Ultrasonic Echo

# 3. Setup pins as Input or Output
GPIO.setup(PIN_TOUCH, GPIO.IN)
GPIO.setup(PIN_VIBRATION, GPIO.OUT)
GPIO.setup(PIN_TRIGGER, GPIO.OUT)
GPIO.setup(PIN_ECHO, GPIO.IN)

# Ensure outputs are off to start
GPIO.output(PIN_VIBRATION, GPIO.LOW)
GPIO.output(PIN_TRIGGER, GPIO.LOW)

print("System ready. Waiting for touch sensor input...")
time.sleep(1)  # Let the ultrasonic sensor settle

try:
    while True:
        # Check if touch sensor is pressed (1 means touched)
        if GPIO.input(PIN_TOUCH) == 1:

            # Turn ON the vibration motor
            GPIO.output(PIN_VIBRATION, GPIO.HIGH)

            # --- Start Ultrasonic Measurement ---
            # Send 10us pulse to Trigger
            GPIO.output(PIN_TRIGGER, GPIO.HIGH)
            time.sleep(0.00001)
            GPIO.output(PIN_TRIGGER, GPIO.LOW)

            # Wait for Echo pin to go HIGH (record start time)
            while GPIO.input(PIN_ECHO) == 0:
                t1 = time.time()

            # Wait for Echo pin to go LOW (record end time)
            while GPIO.input(PIN_ECHO) == 1:
                t2 = time.time()

            # Calculate distance
            pulse_duration = t2 - t1
            distance_cm = (pulse_duration * 1000000) / 58

            print(f"Sensor Touched! Vibration ON. Distance: {distance_cm:.2f} cm")

            # Small delay to prevent console flooding and allow the ultrasonic sensor to reset
            time.sleep(0.1)

        else:
            # Turn OFF vibration motor when finger is removed
            GPIO.output(PIN_VIBRATION, GPIO.LOW)

            # Sleep briefly to reduce CPU usage while waiting for the next touch
            time.sleep(0.05)

except KeyboardInterrupt:
    # Graceful exit if you stop the script in PyCharm
    print("\nProgram stopped by user.")
finally:
    # Always clean up the GPIO pins
    GPIO.cleanup()
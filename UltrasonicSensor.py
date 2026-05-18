import RPi.GPIO as GPIO
import time

# 1. Define GPIO numbering mode
# Using BCM as shown in your example code
GPIO.setmode(GPIO.BCM)

# 2. Define pins for Trigger and Echo
# Based on your table: Trig is GPIO16 (Pin 36) and Echo is GPIO12 (Pin 32)
PIN_TRIGGER = 16
PIN_ECHO = 12

# 3 & 4. Define Trigger pin as output, Echo pin as input
GPIO.setup(PIN_TRIGGER, GPIO.OUT)
GPIO.setup(PIN_ECHO, GPIO.IN)

try:
    # 5. Set Trigger pin to false (LOW) and wait for 1 sec to settle
    print("Calibrating sensor...")
    GPIO.output(PIN_TRIGGER, GPIO.LOW)
    time.sleep(1)

    print("Starting measurement. Press Ctrl+C to stop.")

    # 6. while 1 (infinite loop)
    while True:
        # Set Trigger for 10µs to TRUE and reset afterwards
        GPIO.output(PIN_TRIGGER, GPIO.HIGH)
        time.sleep(0.00001)  # 10 microseconds
        GPIO.output(PIN_TRIGGER, GPIO.LOW)

        # Measure t1 as long as echo pin is FALSE (0)
        # This records the time just before the echo signal goes high
        while GPIO.input(PIN_ECHO) == 0:
            t1 = time.time()

        # Measure t2 as long as echo pin is TRUE (1)
        # This records the time just after the echo signal drops back to low
        while GPIO.input(PIN_ECHO) == 1:
            t2 = time.time()

        # Calculate pulse duration in seconds
        pulse_duration = t2 - t1

        # Calculate distance and show it in the consoleF
        # Formula from your slide: distance (cm) = time (µs) / 58
        duration_microsec = pulse_duration * 1000000
        distance_cm = duration_microsec / 58

        print(f"Distance: {distance_cm:.2f} cm")

        # Small delay to prevent console flooding and allow the sensor to reset
        time.sleep(0.1)

except KeyboardInterrupt:
    # Graceful exit when you stop the script in PyCharm console
    print("\nMeasurement stopped by user.")
finally:
    # Always clean up the GPIO pins when the script ends
    GPIO.cleanup()
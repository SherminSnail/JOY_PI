
from Adafruit_LED_Backpack import SevenSegment
import time
segment = SevenSegment.SevenSegment(address=0x70)

segment.begin()

StringVariable = '6969'



digit = 0

for character in StringVariable:
    segment.set_digit(digit, character)
    digit += 1
    time.sleep(1)
    segment.write_display()

    digit=0
    waqt=00000
    while waqt<1000;
        for i in waqt:
            segment.set_digit(digit,i)
            digit+=1
            segment.write_display()
        digit=0
        waqt+=1
        time.sleep(0.1)
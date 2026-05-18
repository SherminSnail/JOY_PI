import wiringpi2 as WiPi
from time import sleep


WiPi.wiringPiSetupGpio()

SwitchPins = [13, 19, 25]
Direction = ["Down", "Right", "Left"]
OutputPins = [27, 18, 21]
Actuator = ["Vibration", "Relay", "Buzzer"]


for i in SwitchPins:
    WiPi.pinMode(i, 0)
    WiPi.pullUpDnControl(i,0)
for j in OutputPins:
    WiPi.pinMode(j, 1)
    WiPi.pullUpDnControl(j, 0)
while 1:
    for pin in range(0,len(SwitchPins)):
        if not WiPi.digitalRead(SwitchPins[pin]):
            print(Direction[pin])
            print(Actuator[pin])
            WiPi.digitalWrite(OutputPins[pin],1)
            sleep(0.1)
            WiPi.digitalWrite(OutputPins[pin], 0)


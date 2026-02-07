from gpiozero import AngularServo
from time import sleep
#import random - antud koodi versioonis pole vaja

servo = AngularServo(23, min_pulse_width=0.0006, max_pulse_width=0.0023)
servo.angle = -20
sleep(4)
servo.angle = -70
sleep(1)
exit()
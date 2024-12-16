import RPi.GPIO as GPIO
from time import sleep

GPIO.setmode(GPIO.BOARD)
GPIO.setup(10, GPIO.OUT)
pwm=GPIO.PWM(10, 50)
pwm.start(7)

pwm.ChangeDutyCycle(12)
sleep(5)

pwm.ChangeDutyCycle(7)
sleep(1)

pwm.stop()
GPIO.cleanup()


import RPi.GPIO as GPIO
from time import sleep
import signal
import sys

BOUNCETIME = 50
FREQUENCY = 50

SENSOR_GPIO = 8
MOTOR_GPIO = 10

MOTOR_START_POSITION = 10
MOTOR_TARGET_POSIOTION = 5

GPIO.setmode(GPIO.BOARD)
GPIO.setup(MOTOR_GPIO, GPIO.OUT)
GPIO.setup(SENSOR_GPIO, GPIO.IN)

pwm=GPIO.PWM(MOTOR_GPIO, FREQUENCY)
pwm.start(0)

def signal_handler(sig, frame):
    pwm.stop()
    GPIO.cleanup
    sys.exit(0)

def sensor_detect_move(channel):
    if GPIO.input(SENSOR_GPIO):
        pwm.ChangeDutyCycle(MOTOR_TARGET_POSIOTION)
        sleep(5)
        # set motor back to starting posiotion
        pwm.ChangeDutyCycle(MOTOR_START_POSITION)
        sleep(1)
        print("barrier closed")
    

GPIO.add_event_detect(SENSOR_GPIO, GPIO.FALLING, callback=sensor_detect_move, bouncetime=BOUNCETIME)

signal.signal(signal.SIGINT, signal_handler)
signal.pause() 

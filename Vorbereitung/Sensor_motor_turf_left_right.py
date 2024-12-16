import RPi.GPIO as GPIO
from time import sleep
import signal
import sys
import random

BOUNCETIME = 50
FREQUENCY = 50

SENSOR_GPIO = 8
MOTOR_1_GPIO = 10
MOTOR_2_GPIO = 12

# Micro Srvo 9g SG90
MOTOR_1_START_POSITION = 10
MOTOR_1_TARGET_POSIOTION = 5

# KUMAN KY61
MOTOR_2_START_POSITION = 12
MOTOR_2_TARGET_POSIOTION = 7

GPIO.setmode(GPIO.BOARD)

GPIO.setup(MOTOR_1_GPIO, GPIO.OUT)
GPIO.setup(MOTOR_2_GPIO, GPIO.OUT)

GPIO.setup(SENSOR_GPIO, GPIO.IN)

pwm_left = GPIO.PWM(MOTOR_1_GPIO, FREQUENCY)
pwm_right = GPIO.PWM(MOTOR_2_GPIO, FREQUENCY)

pwm_left.start(0)
pwm_right.start(0)

def signal_handler(sig, frame):
    pwm.stop()
    GPIO.cleanup
    sys.exit(0)

def sensor_detect_move(channel):
    if GPIO.input(SENSOR_GPIO):
        random_number = random.randint(1, 2)
        if random_number == 1:
            pwm_left.ChangeDutyCycle(MOTOR_1_TARGET_POSIOTION)
            sleep(5)
            # set motor back to starting posiotion
            pwm_left.ChangeDutyCycle(MOTOR_1_START_POSITION)
            sleep(1)
            print("turn left")
        if random_number == 2:
            pwm_right.ChangeDutyCycle(MOTOR_2_TARGET_POSIOTION)
            sleep(5)
            # set motor back to starting posiotion
            pwm_right.ChangeDutyCycle(MOTOR_2_START_POSITION)
            sleep(1)
            print("turn right")
            
            
GPIO.add_event_detect(SENSOR_GPIO, GPIO.FALLING, callback=sensor_detect_move, bouncetime=BOUNCETIME)

signal.signal(signal.SIGINT, signal_handler)
signal.pause() 
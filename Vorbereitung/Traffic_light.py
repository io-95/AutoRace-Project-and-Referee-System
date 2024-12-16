import RPi.GPIO as GPIO
from time import sleep

LED_RED = 8
LED_YELLOW = 10
LED_GREEN = 12

GPIO.setmode(GPIO.BOARD)
GPIO.setup(LED_RED, GPIO.OUT)
GPIO.setup(LED_YELLOW, GPIO.OUT)
GPIO.setup(LED_GREEN, GPIO.OUT)

GPIO.output(LED_RED, GPIO.LOW)
GPIO.output(LED_YELLOW, GPIO.LOW)
GPIO.output(LED_GREEN, GPIO.LOW)

while True:
    GPIO.output(LED_RED, GPIO.HIGH)
    sleep(5)
    GPIO.output(LED_RED, GPIO.LOW)
    GPIO.output(LED_YELLOW, GPIO.HIGH)
    sleep(5)
    GPIO.output(LED_YELLOW, GPIO.LOW)
    GPIO.output(LED_GREEN, GPIO.HIGH)
    sleep(5)
    GPIO.output(LED_GREEN, GPIO.LOW)

import RPi.GPIO as GPIO
import signal
import sys

def signal_handler(sig, frame):
    GPIO.cleanup
    sys.exit(0)

def sensor_passed_callback(channel):
    if GPIO.input(SENSOR_GPIO):
        print("Sensor Passed")

SENSOR_GPIO = 8

GPIO.setmode(GPIO.BOARD)
GPIO.setup(SENSOR_GPIO, GPIO.IN)

GPIO.add_event_detect(SENSOR_GPIO, GPIO.RISING, callback=sensor_passed_callback, bouncetime=50)

signal.signal(signal.SIGINT, signal_handler)
signal.pause()
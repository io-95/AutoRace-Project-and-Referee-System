from time import time, sleep
import RPi.GPIO as GPIO
import signal
import sys

SENSOR_GPIO = 8

GPIO.setmode(GPIO.BOARD)
GPIO.setup(SENSOR_GPIO, GPIO.IN)

sensor_passed_counter = 0

start = 0

racetime_dictionary = {
    "Traffic sighn" : 0,
    "Barrier" : 0,
    "Finish" : 0
}

def signal_handler(sig, frame):
    GPIO.cleanup
    sys.exit(0)

def sensor_passed_callback(channel):
    global sensor_passed_counter
    global start
    
    if GPIO.input(SENSOR_GPIO):
        sensor_passed_counter += 1
        if sensor_passed_counter % 4 == 1:
            print("Time started")
            start = time()
        if sensor_passed_counter % 4 == 2:
            print("Traffic sighn sensor reached")
            racetime_dictionary["Traffic sighn"] = time() - start
        if sensor_passed_counter % 4 == 3:
            print("Barrier sensor reached")
            racetime_dictionary["Barrier"] = time() - start
        if sensor_passed_counter % 4 == 0:
            racetime_dictionary["Finish"] = time() - start
            print(racetime_dictionary)


GPIO.add_event_detect(SENSOR_GPIO, GPIO.RISING, callback=sensor_passed_callback, bouncetime=50)

signal.signal(signal.SIGINT, signal_handler)
signal.pause()
import RPi.GPIO as GPIO
from time import sleep, time
import signal
import sys
import random

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
BOUNCETIME = 100

#Traffic light
is_traffic_light_green = False

LED_RED = 12
LED_YELLOW = 10
LED_GREEN = 8

GPIO.setup(LED_RED, GPIO.OUT)
GPIO.setup(LED_YELLOW, GPIO.OUT)
GPIO.setup(LED_GREEN, GPIO.OUT)

GPIO.output(LED_RED, GPIO.LOW)
GPIO.output(LED_YELLOW, GPIO.LOW)
GPIO.output(LED_GREEN, GPIO.LOW)

# Timer
TRAFFIC_LIGHT_SENSOR_GPIO = 22

GPIO.setup(TRAFFIC_LIGHT_SENSOR_GPIO, GPIO.IN)

sensor_passed_counter = 0
start = 0

racetime_dictionary = {
    "Traffic sighn" : 0,
    "Barrier" : 0,
    "Finish" : 0
}

# Traffic sighn sensor and servo motor
TRAFFIC_SIGHN_SENSOR_GPIO = 24
GPIO.setup(TRAFFIC_SIGHN_SENSOR_GPIO, GPIO.IN)

FREQUENCY = 50

MOTOR_LEFT_GPIO = 16
MOTOR_RIGHT_GPIO = 18
GPIO.setup(MOTOR_LEFT_GPIO, GPIO.OUT)
GPIO.setup(MOTOR_RIGHT_GPIO, GPIO.OUT)
pwm_left_motor = GPIO.PWM(MOTOR_LEFT_GPIO, FREQUENCY)
pwm_right_motor = GPIO.PWM(MOTOR_RIGHT_GPIO, FREQUENCY)
pwm_left_motor.start(0)
pwm_right_motor.start(0)
# Micro Srvo 9g SG90
MOTOR_LEFT_START_POSITION = 10
MOTOR_LEFT_TARGET_POSIOTION = 5
MOTOR_RIGHT_START_POSITION = 12
MOTOR_RIGHT_TARGET_POSIOTION = 7

#Barrier sensor and servo motor
BARRIER_SENSOR_GPIO = 26
GPIO.setup(BARRIER_SENSOR_GPIO, GPIO.IN)

MOTOR_BARRIER_GPIO = 32
GPIO.setup(MOTOR_BARRIER_GPIO, GPIO.OUT)
GPIO.setup(BARRIER_SENSOR_GPIO, GPIO.IN)
pwm_barrier_motor=GPIO.PWM(MOTOR_BARRIER_GPIO, FREQUENCY)
pwm_barrier_motor.start(0)
# KUMAN KY61
MOTOR_BARRIER_START_POSITION = 12
MOTOR_BARRIER_TARGET_POSIOTION = 7

def traffic_light():
    global is_traffic_light_green
    
    GPIO.output(LED_GREEN, GPIO.LOW)
    GPIO.output(LED_RED, GPIO.HIGH)
    sleep(1)
    GPIO.output(LED_RED, GPIO.LOW)
    GPIO.output(LED_YELLOW, GPIO.HIGH)
    sleep(1)
    GPIO.output(LED_YELLOW, GPIO.LOW)
    GPIO.output(LED_GREEN, GPIO.HIGH)
    is_traffic_light_green = True
    
def traffic_light_sensor_passed_callback(channel):
    global sensor_passed_counter
    global start
    
    if is_traffic_light_green == True:
        if GPIO.input(TRAFFIC_LIGHT_SENSOR_GPIO):
            sensor_passed_counter += 1
            if sensor_passed_counter % 2 == 1:
                print("Time started")
                start = time()
            if sensor_passed_counter % 2 == 0:
                racetime_dictionary["Finish"] = time() - start
                print(racetime_dictionary)
                cleanup()
            
def traffic_sign_sensor_passed_callback(channel):
    global sensor_passed_counter
    global start
    
    if is_traffic_light_green == True:
        if GPIO.input(TRAFFIC_SIGHN_SENSOR_GPIO):
            print("Traffic sighn sensor reached")
            racetime_dictionary["Traffic sighn"] = time() - start
            random_number = random.randint(1, 2)
            if random_number == 1:
                pwm_left_motor.ChangeDutyCycle(MOTOR_LEFT_TARGET_POSIOTION)
                sleep(5)
                # set motor back to starting posiotion
                pwm_left_motor.ChangeDutyCycle(MOTOR_LEFT_START_POSITION)
                sleep(1)
                print("turn left")
            if random_number == 2:
                pwm_right_motor.ChangeDutyCycle(MOTOR_RIGHT_TARGET_POSIOTION)
                sleep(5)
                # set motor back to starting posiotion
                pwm_right_motor.ChangeDutyCycle(MOTOR_RIGHT_START_POSITION)
                print("turn right")
            
def barrier_sensor_passed_callback(channel):
    global sensor_passed_counter
    global start
    
    if is_traffic_light_green == True:
        if GPIO.input(BARRIER_SENSOR_GPIO):
            print("Barrier sensor reached")
            racetime_dictionary["Barrier"] = time() - start
            pwm_barrier_motor.ChangeDutyCycle(MOTOR_BARRIER_TARGET_POSIOTION)
            sleep(5)
            # set motor back to starting posiotion
            pwm_barrier_motor.ChangeDutyCycle(MOTOR_BARRIER_START_POSITION)
            print("barrier closed")
        
def cleanup():
    racetime_dictionary["Traffic sighn"] = 0
    racetime_dictionary["Barrier"] = 0
    racetime_dictionary["Finish"] = 0

def signal_handler(sig, frame):
    GPIO.cleanup
    pwm_barrier_motor.stop()
    pwm_right_motor.stop()
    pwm_left_motor.stop()
    GPIO.output(LED_RED, GPIO.LOW)
    GPIO.output(LED_YELLOW, GPIO.LOW)
    GPIO.output(LED_GREEN, GPIO.LOW)
    sys.exit(0)


traffic_light()

GPIO.add_event_detect(TRAFFIC_LIGHT_SENSOR_GPIO, GPIO.RISING, callback=traffic_light_sensor_passed_callback, bouncetime=BOUNCETIME)

GPIO.add_event_detect(TRAFFIC_SIGHN_SENSOR_GPIO, GPIO.RISING, callback=traffic_sign_sensor_passed_callback, bouncetime=BOUNCETIME)

GPIO.add_event_detect(BARRIER_SENSOR_GPIO, GPIO.RISING, callback=barrier_sensor_passed_callback, bouncetime=BOUNCETIME)

signal.signal(signal.SIGINT, signal_handler)
signal.pause()
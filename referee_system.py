import RPi.GPIO as GPIO
from time import sleep, time
import signal
import sys
import random

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
BOUNCETIME = 50

traffic_light_change = False
traffic_sign_sensor = False
barrier_sensor = False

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
timer = time()
start = 0

racetime_dictionary = {
    "Traffic sighn" : 0,
    "Barrier" : 0,
    "Finish" : 0
}

# Traffic sighn sensor and servo motor
TRAFFIC_SIGHN_SENSOR_GPIO = 24
GPIO.setup(TRAFFIC_SIGHN_SENSOR_GPIO, GPIO.IN)
random_number = 0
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
    global traffic_light_change
    
    if traffic_light_change == True:
        global is_traffic_light_green
        global timer
    
        past_time = time() - timer
    
        if past_time > 0 and past_time <= 1:
            GPIO.output(LED_GREEN, GPIO.LOW)
            GPIO.output(LED_RED, GPIO.HIGH)
        if past_time > 1 and past_time <= 2:
            GPIO.output(LED_RED, GPIO.LOW)
            GPIO.output(LED_YELLOW, GPIO.HIGH)
        if past_time > 2 and past_time <= 3:
            GPIO.output(LED_YELLOW, GPIO.LOW)
            GPIO.output(LED_GREEN, GPIO.HIGH)
            is_traffic_light_green = True
            traffic_light_change = False
    
def traffic_light_sensor_passed_callback(channel):
    if GPIO.input(TRAFFIC_LIGHT_SENSOR_GPIO):
        global sensor_passed_counter
        global start
    
        if is_traffic_light_green == False:
            print("early start detected")
    
        if is_traffic_light_green == True:
            sensor_passed_counter += 1
            if sensor_passed_counter % 2 == 1:
                print("Time started")
                start = time()
            if sensor_passed_counter % 2 == 0:
                racetime_dictionary["Finish"] = time() - start
                print(racetime_dictionary)
                cleanup()
        
            
def traffic_sign_sensor_passed_callback(channel):
    if GPIO.input(TRAFFIC_SIGHN_SENSOR_GPIO): 
        global traffic_sign_sensor
        global timer
        global start
        global random_number
    
        random_number = random.randint(1, 2)
        traffic_sign_sensor = True
        timer = time()
        print("Traffic sighn sensor reached")
        racetime_dictionary["Traffic sighn"] = time() - start
       
def traffic_sign_sensor_passed():
    global traffic_sign_sensor
    
    if traffic_sign_sensor == True:
        global sensor_passed_counter      
        global timer
        global random_number
    
        past_time = time() - timer
        
        if is_traffic_light_green == True:
            if random_number == 1:
                pwm_left_motor.ChangeDutyCycle(MOTOR_LEFT_TARGET_POSIOTION)
                if past_time > 5 and past_time <= 6:
                    # set motor back to starting posiotion
                    pwm_left_motor.ChangeDutyCycle(MOTOR_LEFT_START_POSITION)
                    traffic_sign_sensor = False
            if random_number == 2:
                pwm_right_motor.ChangeDutyCycle(MOTOR_RIGHT_TARGET_POSIOTION)
                if past_time > 5 and past_time <= 6:
                    # set motor back to starting posiotion
                    pwm_right_motor.ChangeDutyCycle(MOTOR_RIGHT_START_POSITION)
                    traffic_sign_sensor = False
       
def barrier_sensor_passed_callback(channel):    
    if is_traffic_light_green == True:
        if GPIO.input(BARRIER_SENSOR_GPIO):
            global start
            global barrier_sensor
            global timer
            
            print("Barrier sensor reached")
            racetime_dictionary["Barrier"] = time() - start
            timer = time()
            barrier_sensor = True
            
            
def barrier_sensor_passed():
    global barrier_sensor
    
    if barrier_sensor == True:
        if is_traffic_light_green == True:
            global timer
            
            past_time = time() - timer
            
            pwm_barrier_motor.ChangeDutyCycle(MOTOR_BARRIER_TARGET_POSIOTION)

            if past_time > 5 and past_time <= 6:
                # set motor back to starting posiotion
                pwm_barrier_motor.ChangeDutyCycle(MOTOR_BARRIER_START_POSITION)
                barrier_sensor = False
        
def cleanup():
    global timer
    global traffic_light_change
    
    racetime_dictionary["Traffic sighn"] = 0
    racetime_dictionary["Barrier"] = 0
    racetime_dictionary["Finish"] = 0
    
    # to restart the traffic light
    #traffic_light_change = True
    #timer = time()
    

def signal_handler(sig, frame):
    GPIO.cleanup
    pwm_barrier_motor.stop()
    pwm_right_motor.stop()
    pwm_left_motor.stop()
    GPIO.output(LED_RED, GPIO.LOW)
    GPIO.output(LED_YELLOW, GPIO.LOW)
    GPIO.output(LED_GREEN, GPIO.LOW)
    sys.exit(0)


GPIO.add_event_detect(TRAFFIC_LIGHT_SENSOR_GPIO, GPIO.RISING, callback=traffic_light_sensor_passed_callback, bouncetime=BOUNCETIME)

GPIO.add_event_detect(TRAFFIC_SIGHN_SENSOR_GPIO, GPIO.RISING, callback=traffic_sign_sensor_passed_callback, bouncetime=BOUNCETIME)

GPIO.add_event_detect(BARRIER_SENSOR_GPIO, GPIO.RISING, callback=barrier_sensor_passed_callback, bouncetime=BOUNCETIME)

traffic_light_change = True

while True:
    traffic_light()
    traffic_sign_sensor_passed()
    barrier_sensor_passed()


signal.signal(signal.SIGINT, signal_handler)
signal.pause()

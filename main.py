from microbit import *
import kitronik_i2c_16_servo as servo_driver  # or appropriate import

# Optional: initialize servos (depends on the library)
servo_driver.init()

# Servo channel numbers
LEFT   = servo_driver.Servos.Servo1
RIGHT  = servo_driver.Servos.Servo2

# Define roll angles (tune as needed)
NEUTRAL = 90
LEFT_UP = 60
LEFT_DOWN = 120
RIGHT_UP = 120
RIGHT_DOWN = 60

while True:
    if button_a.is_pressed():
        # Roll left: left aileron up, right down
        display.show("<")
        servo_driver.servoWrite(LEFT,  LEFT_UP)
        servo_driver.servoWrite(RIGHT, RIGHT_DOWN)

    elif button_b.is_pressed():
        # Roll right: left aileron down, right up
        display.show(">")
        servo_driver.servoWrite(LEFT,  LEFT_DOWN)
        servo_driver.servoWrite(RIGHT, RIGHT_UP)

    else:
        # Neutral
        display.clear()
        servo_driver.servoWrite(LEFT,  NEUTRAL)
        servo_driver.servoWrite(RIGHT, NEUTRAL)

    sleep(50)

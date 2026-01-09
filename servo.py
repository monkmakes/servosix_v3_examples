from machine import Pin, PWM
from time import sleep

servoA = PWM(Pin(21))
servoA.freq(50) # pulse every 20ms

def set_angle(servo, angle, min_pulse_us=500, max_pulse_us=2500):
    us_per_degree = (max_pulse_us - min_pulse_us) / 180
    pulse_us = us_per_degree * angle + min_pulse_us
    # duty 0 to 1023. At 50Hz, each duty_point is 20000/65535 = 0.305 µs/duty_point
    duty = int(pulse_us / 0.305)
    servo.duty_u16(duty)
    
min_angle = 0
max_angle = 180
period = 0.02

while True:
    for angle in range(min_angle, max_angle):
        set_angle(servoA, angle)
        sleep(period)
    for angle in range(max_angle, min_angle, -1):
        set_angle(servoA, angle)
        sleep(period)


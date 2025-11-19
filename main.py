#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch, DataLog
from pybricks.robotics import DriveBase
from pybricks.media.ev3dev import SoundFile, ImageFile


# This program requires LEGO EV3 MicroPython v2.0 or higher.
# Click "Open user guide" on the EV3 extension tab for more information.


# Create your objects here.
ev3 = EV3Brick()


# # Write your program here.
# ev3.speaker.beep()

left_motor = Motor(Port.A)
right_motor = Motor(Port.D)

robot = DriveBase(left_motor, right_motor, 55.5, 104)

# robot.turn(360)

#p.16
# robot.drive(100,0)
# wait(2000)
# robot.stop()
# robot.turn(90)
# robot.drive(100,0)
# wait(2000)
# robot.stop()
# robot.turn(90)
# robot.drive(100,0)
# wait(2000)
# robot.stop()

# cs=ColorSensor(Port.S1)

# while True :
#     if cs.color() == Color.WHITE :
#         robot.drive(100,-20)
#     else :
#         robot.drive(100,20)

# BLACK = 9
# WHITE = 85
# line_sensor=ColorSensor(Port.S1)
# threshold = (BLACK + WHITE) / 2

# DRIVE_SPEED = 100
# PROPORIONAL_GAIN = 1.2

# while True :
#     deviation = line_sensor.reflection() - threshold
#     turn_rate = PROPORIONAL_GAIN * deviation
#     robot.drive(DRIVE_SPEED, turn_rate)
#     wait(10)

left_color = ColorSensor(Port.S1)
right_color = ColorSensor(Port.S4)

threshold = 50
kp = 1.2

now_dir = 1
target_dir = 4
turn_table = [0,90,180,-90]

direction = (target_dir - now_dir)%4
angle = turn_table[direction]


ev3.speaker.beep()

for i in range(1):
    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if left_reflection < 30:  #검정
            robot.stop()
            break
        else:
            error = right_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)

    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if left_reflection > 30: #흰색
            robot.stop()
            break
        else:
            error = right_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)
  
robot.turn(angle)
wait(10)
now_dir = 4
target_dir = 1
direction = (target_dir - now_dir)%4
angle = turn_table[direction]
for i in range(2):
    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if left_reflection < 30:  #검정
            robot.stop()
            break
        else:
            error = right_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)

    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if left_reflection > 30: #흰색
            robot.stop()
            break
        else:
            error = right_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)
   
robot.turn(angle)
robot.straight(20)
wait(10)
now_dir = 1
target_dir = 2
direction = (target_dir - now_dir)%4
angle = turn_table[direction]
for i in range(2):
    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if right_reflection < 30:  #검정
            robot.stop()
            break
        else:
            error = left_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)

    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if right_reflection > 30: #흰색
            robot.stop()
            break
        else:
            error = left_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)

robot.turn(angle)
wait(10)
now_dir = 2
target_dir = 1
direction = (target_dir - now_dir)%4
angle = turn_table[direction]
for i in range(2):
    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if right_reflection < 30:  #검정
            robot.stop()
            break
        else:
            error = left_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)

    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if right_reflection > 30: #흰색
            robot.stop()
            break
        else:
            error = left_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)

 
robot.turn(angle)
wait(10)
now_dir = 2
target_dir = 1
direction = (target_dir - now_dir)%4
angle = turn_table[direction]
for i in range(1):
    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if left_reflection < 30:  #검정
            robot.stop()
            break
        else:
            error = right_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)

    while True:
        left_reflection = left_color.reflection()
        right_reflection = right_color.reflection()
        if left_reflection > 30: #흰색
            robot.stop()
            break
        else:
            error = right_reflection - threshold
            turn_rate = kp*error
            robot.drive(100, turn_rate)
        wait(10)

robot.straight(20)
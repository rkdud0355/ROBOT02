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


# Write your program here.

#모터와 센서 정의#####
left_motor = Motor(Port.A)
right_motor = Motor(Port.D)
robot = DriveBase(left_motor, right_motor, 55.5, 104)
grab_motor= Motor(Port.B)

left_sensor = ColorSensor(Port.S1)
right_sensor = ColorSensor(Port.S4)
object_detector = ColorSensor(Port.S3)
ultra_sensor = UltrasonicSensor(Port.S2)

####################
N, E, S, W = 1, 2, 3, 4

# start=(0,0)
# goal=(2,-1)
# now_dir=E

# (fx, fy), now_dir = move_mangattan(start,goal, now_dir)

# ev3.screen.clear()
# ev3.screen.print("Done:",fx, fy, "dir", now_dir)
# ev3.speaker.beep()
#####################
# threshold = 50
# kp = 1.2

# target_dir = 4
# turn_table = [0,90,180,-90]

# direction = (target_dir - now_dir)%4
# angle = turn_table[direction]

####왼쪽센서 검증,오른쪽 센서 라인트래싱####
def left_test(a):
    threshold = 50
    for i in range(a):
        while True:
            left_reflection = left_sensor.reflection()
            right_reflection = right_sensor.reflection()
            if left_reflection < 30:  #검정
                robot.stop()
                break
            else:
                error = right_reflection - threshold
                turn_rate = kp*error
                robot.drive(speed, turn_rate)
            wait(10)
        while True:
            left_reflection = left_sensor.reflection()
            right_reflection = right_sensor.reflection()
            if left_reflection > 30: #흰색
                robot.stop()
                break
            else:
                error = right_reflection - threshold
                turn_rate = kp*error
                robot.drive(speed, turn_rate)
            wait(10)

    # robot.turn(angle)
    # wait(10)
    # now_dir = 4
    # target_dir = 1
    # direction = (target_dir - now_dir)%4
    # angle = turn_table[direction]

####오른쪽센서 검증,왼쪽 센서 라인트래싱####
def right_test(b):
    threshold = 50
    for i in range(b):
        while True:
            left_reflection = left_sensor.reflection()
            right_reflection = right_sensor.reflection()
            if right_reflection < 30:  #검정
                robot.stop()
                break
            else:
                error = left_reflection - threshold
                turn_rate = kp*error
                robot.drive(100, turn_rate)
            wait(10)

        while True:
            left_reflection = left_sensor.reflection()
            right_reflection = right_sensor.reflection()
            if right_reflection > 30: #흰색
                robot.stop()
                break
            else:
                error = left_reflection - threshold
                turn_rate = kp*error
                robot.drive(100, turn_rate)
            wait(10)
#라인트래싱
def left_line_following(speed, kp): #왼쪽 센서로 라인트래싱
    threshold = 50
    left_reflection = left_sensor.reflection()
    error = left_reflection - threshold
    turn_rate = kp * error
    robot.drive(speed, turn_rate)

def right_line_following(speed, kp): #오른쪽 센서로 라인트래싱
    threshold = 50 
    right_reflection = right_sensor.reflection()
    error = right_reflection - threshold
    turn_rate = -kp*error
    robot.drive(speed, turn_rate)
#무브
def n_move(n, direction = "right"):
    for _ in range(n) :
        if direction == "right" :
            while right_sensor.reflection() > 50:
                left_line_following(100, 1.2) 
            while right_sensor.reflection() <= 50:
                right_line_following(100, 1.2)
        elif direction == "left":
            while left_sensor.reflection() > 50:
                right_line_following(100, 1.2) 
            while left_sensor.reflection() <= 50:
                left_line_following(100, 1.2)
    robot.stop()

# #### 이동해라(작성요망)#####
# def follow_line_one_cell():
#     right_test(2)
#     right_test(1)

# ##### 맨해튼 ####
# def move_manhattan(start_xy, goal_xy, now_dir):
#     x,y = start_xy
#     gx,gy = goal_xy
#     dx = gx - x
#     dy = gy - y

#     if dx != 0: 
#         target_dir = E if dy > 0 else W
#         now_dir =turn_min(now_dir, target_dir)
#         steps = abs(dx)
#         for _ in range(steps)  :
#             follow_line_one_cell()
#             x += 1 if target_dir == E else -1
#     if dy != 0:
#         target_dir = N if dy > 0 else S
#         now_dir =turn_min(now_dir, target_dir)
#         steps = abs(dy)
#         for _ in range(steps)  :
#             follow_line_one_cell()
#             y += 1 if target_dir == N else -1

#     return (x,y), now_dir

#잡기
def grab_object() :
    grab_motor.run_until_stalled(200, then = Stop.COAST, duty_limit=50)
#놓기
def release_object() :
    grab_motor.run_until_stalled(-200, then = Stop.COAST, duty_limit = 50)

#### 코드작성 #####
#01 정의#
#안바뀌는 변수#
kp = 1.2
speed=100
robot.settings(turn_rate=50)
#계속바뀌는 변수#
count=0
direction=" "
object_color=0
#02 버튼 누르면 시작하기#
release_object()#팔열기
print("시작을 기다리는중")
while True :
    if Button.LEFT in ev3.buttons.pressed():
        break
print("시작")
ev3.speaker.beep()
wait(10)

#03 거리 측정해서 이동하기
robot.straight(100) #10cm앞으로 이동
n_move(1,direction="left")
while ultra_sensor.distance() > 45:
     left_line_following(speed, kp)
robot.stop()
#04 1번 위치에 있는 물건 잡고 색상 판별
grab_object()
wait(500)
object_color = object_detector.color()
print("Detected object color:", object_color)
#05 색상에 맞춰 빨간 영역/파란 영역으로 이동
if object_color == Color.RED:
    robot.turn(180)
    robot.straight(150)
    robot.turn(-90)
    right_test(1)
    robot.turn(90)
    right_test(1)
    robot.straight(20)
    release_object()

elif object_color == Color.BLUE :
    robot.turn(180)
    robot.straight(150)
    robot.turn(-90)
    right_test(2)
    robot.turn(90)
    right_test(1)
    robot.straight(20)
    release_object()

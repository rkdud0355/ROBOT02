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
#정의
left_motor = Motor(Port.A)
right_motor = Motor(Port.D)
grab_motor= Motor(Port.B)

left_sensor = ColorSensor(Port.S1)
right_sensor = ColorSensor(Port.S4)
object_detector = ColorSensor(Port.S3)
ultra_sensor = UltrasonicSensor(Port.S2)

robot = DriveBase(left_motor, right_motor, 55.5, 104)
#의심 정의
N, E, S, W = 1, 2, 3, 4

#라인트래싱 코드
####왼쪽센서 검증, 오른쪽 센서 라인트래싱####
def left_test(a):
    kp = 1.2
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
                robot.drive(100, turn_rate)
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
                robot.drive(100, turn_rate)
            wait(10)

####오른쪽센서 검증, 왼쪽 센서 라인트래싱####
def right_test(b):
    kp = 1.2
    threshold = 50
    speed = 100
    found=False
    b_m=0

    for i in range(b):
        while True:
            left_reflection = left_sensor.reflection()
            right_reflection = right_sensor.reflection()
            if right_reflection < 30:  #검정
                robot.stop()
                b_m+=1
                break
            else:
                # if ultra_sensor.distance() < 40:
                #     robot.stop()
                #     robot.straight(50)
                #     grab_object()
                #     wait(500)
                #     robot.turn(180)
                #     wait(1000)
                #     left_test(b_m)
                #     print(b_m)
                #     wait(10)
                #     found=True
                #     break
                error = left_reflection - threshold
                turn_rate = kp*error
                robot.drive(speed, turn_rate)
            wait(10)
        # if found==True:
        #     break
        else:
            while True:
                left_reflection = left_sensor.reflection()
                right_reflection = right_sensor.reflection()
                if right_reflection > 30: #흰색
                    robot.stop()
                    break
                else:
                    error = left_reflection - threshold
                    turn_rate = kp*error
                    robot.drive(speed, turn_rate)
                wait(10)
####오른쪽센서 검증, 왼쪽 센서 라인트래싱 후진 버전####
# def back_right_test(a):
#     kp = 1.2
#     threshold = 50
#     speed=-100

#     for i in range(a):
#         while True:
#             left_reflection = left_sensor.reflection()
#             right_reflection = right_sensor.reflection()
#             if right_reflection < 30:  #검정
#                 robot.stop()
#                 break
#             else:
#                 error = left_reflection - threshold
#                 turn_rate = kp*error
#                 robot.drive(speed, turn_rate)
#             wait(10)
#         while True:
#             left_reflection = left_sensor.reflection()
#             right_reflection = right_sensor.reflection()
#             if right_reflection > 30: #흰색
#                 robot.stop()
#                 break
#             else:
#                 error = left_reflection - threshold
#                 turn_rate = kp*error
#                 robot.drive(speed, turn_rate)
#             wait(10)
#잡기
def grab_object() :
    grab_motor.run_until_stalled(200, then = Stop.COAST, duty_limit=50)
#놓기
def release_object() :
    grab_motor.run_until_stalled(-200, then = Stop.COAST, duty_limit = 50)

#시작
#mini start로 이동
release_object() #팔열기
print("시작을 기다리는중")
while True :
    if Button.LEFT in ev3.buttons.pressed():
        break
print("시작")
ev3.speaker.beep()
wait(10)

right_test(1)
#mini_start 도착
#라인 1 조사
for _ in range(2):
    right_test(3)
    robot.straight(180)
    robot.turn(-90)
    wait(1000)
    #색깔 판단
    object_color = object_detector.color()
    print("Detected object color:", object_color)
    wait(1000)

    if object_color == Color.RED :
        right_test(1)
        robot.turn(90)
        wait(10)
        right_test(1)
        robot.straight(100)
        release_object()
        robot.straight(100)
        robot.straight(-300)
        wait(1000)
        robot.turn(180)
        wait(10)
        left_test(1)
        robot.turn(-90)
        wait(10)
        left_test(1)
        robot.turn(90)
        wait(10)
        robot.striaght(20)

    elif object_color == Color.BLUE :
        right_test(2)
        robot.turn(90)
        wait(10)
        right_test(1)
        robot.straight(100)
        wait(10)
        release_object()
        robot.straight(100)
        robot.straight(-300)
        wait(1000)
        robot.turn(180)
        wait(10)
        left_test(1)
        robot.turn(-90)
        wait(10)
        left_test(2)
        robot.turn(90)
        wait(10)
        robot.striagt(20)

    # mini_start 도착g
#블루 RGB로 바꾸기
#바닥도 reflection 바꾸기(검정 파랑또는 파랑 흰색이랑 오해하는중)
#맨해튼
#여러개 시도해보기
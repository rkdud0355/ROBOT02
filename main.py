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

#함수
def right_tr():
    kp = 1.2
    threshold = 50
    while True:
        left_reflection = left_sensor.reflection()
        right_reflection = right_sensor.reflection()
        if left_reflection < 30:  #검정
            robot.stop()
            break
        else:
            error = threshold - right_reflection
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
def left_tr():
    kp = 1.2
    threshold = 50
    speed = 100
    while True:
        left_reflection = left_sensor.reflection()
        right_reflection = right_sensor.reflection()
        if right_reflection < 30:  #검정
            robot.stop()
            break
        else:
            error = left_reflection - threshold
            turn_rate = kp*error
            robot.drive(speed, turn_rate)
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
            robot.drive(speed, turn_rate)
        wait(10)

#잡기
def grab_object() :
    grab_motor.run_until_stalled(200, then = Stop.COAST, duty_limit=50)
#놓기
def release_object() :
    grab_motor.run_until_stalled(-200, then = Stop.COAST, duty_limit = 50)


from collections import deque

MAP123 = [
    ".........",  
    "##.#.#.#.",  
    "...#.....", 
    "##.#.#.#.",  
    "...#....."   
]
MAP56 = [
    ".........",  
    "##.###.#.",  
    "...#.....", 
    "##.#.#.#.",  
    "...#....."   
]
MAP7_11 = [
    ".........",  
    "##.#####.",  
    "...#.....", 
    "##.#.#.#.",  
    "...#....."   
]
MAP10_9 = [
    ".........",  
    "##.###.#.",  
    "...#.#...", 
    "##.#.#.#.",  
    "...#....."   
]
# MAP=
# G = [[1 if c == "#" else 0 for c in r] for r in MAP]
# H, W = len(G), len(G[0])

def bfs(s, g):

    dist = [[None]*W for _ in range(H)]
    prev = [[None]*W for _ in range(H)]
    q = deque([s])
    dist[s[1]][s[0]] = 0
    while q:
        x, y =  q.popleft()
        if (x,y) == g:
            break
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = x+dx, y+dy
            if 0 <= nx < W and 0<=ny<H and not G[ny][nx] and dist[ny][nx] is None:
                dist[ny][nx] = dist[y][x]+1
                prev[ny][nx] = (x,y)
                q.append((nx,ny))
    path = []
    if (0 <= g[0] < W and 0 <= g[1] < H) and (dist[g[1]][g[0]] is not None):
        p = g
        while p:
            path.append(p)
            p = prev[p[1]][p[0]]
        path.reverse()
    return path, dist

def show(path, dist) :
    grid = [['#' if G[y][x] else '.' for x in range(W)] for y in range(H)]
    for x,y in path:
        if (x,y) not in (S,E) : grid[y][x] = '*'
    if 0 <= S[0] < W and 0 <= S[1] < H: 
        grid[S[1]][S[0]] = 'S'
    if 0 <= E[0] < W and 0 <= E[1] < H: 
        grid[E[1]][E[0]] = 'G'
    print("===경로 앱===")
    for r in grid: print(''.join(r))
    print("\n===거리 히트맵===")
    for r in dist:
        print(' '.join(' .' if d is None else "{:2d}".format(d) for d in r))
    print("\n경로:", path)
    print("길이:", len(path)-1 if path else "없음")

# if __name__ == "__main__" :

#     path, dist = bfs(S, E)!!
#     print("===현재 MAP 출력===")
#     for r in MAP:
#         print(r)
#     print()
#     show(path, dist)


N_d, E_d, S_d, W_d = 1, 2, 3, 4

#로봇의 방향 회전 코드
def turn_min(now_dir, target_dir) :
    diff = (target_dir - now_dir) % 4
    print("t_d",target_dir)
    angle = [0, 90, 180, - 90][diff]
    robot.turn(angle)
    wait(1000)
    print("angle",angle)
    return target_dir

#로봇의 Manhattan 경로 이동 코드
def move_manhatan(start_xy, goal_xy, now_dir):

    #->반환 (최종 좌표, 최종 방향)
    x,y = start_xy
    gx, gy = goal_xy

    dx = gx- x #->  ? 값이 + : 동쪽, -: 서쪽 이동
    dy = gy- y #          + : 북쪽 , - : 남쪽 이동 

    #-> X축 이동 코드
    if dx < 0 :
        target_dir = E_d if dx > 0 else W_d 
        now_dir = turn_min(now_dir, target_dir)
        steps = abs(dx)//2
        for _ in range(steps):
            robot.straight(60) 
            wait(50)
            right_tr()
            x += 2 if target_dir == E_d else -2
    if dx > 0 :
        target_dir = E_d if dx > 0 else W_d
        now_dir = turn_min(now_dir, target_dir)
        steps = abs(dx)//2
        for _ in range(steps):
            robot.straight(60)
            wait(50)
            left_tr()
            x += 2 if target_dir == E_d else -2
    
    #-> y축 이동 코드
    if dy < 0 :
        target_dir = S_d if dy > 0 else W_d
        now_dir = turn_min(now_dir, target_dir)
        steps = abs(dy)//2
        for _ in range(steps) :
            robot.straight(60)
            wait(50)           
            right_tr()
            y+= 2 if target_dir == N_d else -2
    if dy > 0 :
        target_dir = S_d if dy > 0 else W_d
        now_dir = turn_min(now_dir, target_dir)
        steps = abs(dy)//2
        for _ in range(steps) :
            robot.straight(60)
            wait(50)
            left_tr()
            y+= 2 if target_dir == N_d else -2
    return(x,y), now_dir
# 좌표 계산
ev3.speaker.beep()

#시작/도착 좌표(격자), 초기 방향(N)
# start = (0,0)
# goal = (3,2) #동쪽3칸,북쪽 2칸 = > '맨해튼 거리 5"
# now_dir = E  #(현재 방향)
# (fx,fy) , now_dir = move_manhattan(start, goal, now_dir)

# ev3.screen.clear()
# ev3.screen.print("Done:", fx, fy,"dir", now_dir)
# ev3.spearker.beep()

def new_path_m(path):
    print(path)
    new_path = []
    for idx in range(len(path)):
        if idx % 2 == 1:
            continue
        new_path.append(path[idx])
    print("new_path")
    print(new_path)
    return new_path

def go():
    global S, E, now_dir
    path, dist = bfs(S,E)
    new_path=new_path_m(path)
    show(path, dist)

    for i in range(len(new_path)-1):
        (fx,fy), now_dir = move_manhatan(new_path[i], new_path[i+1], now_dir)
    print("Done:", fx, fy,"dir", now_dir)
    ev3.speaker.beep()

    return (fx,fy), now_dir

def think():
    global S, E,now_dir
    object_color = object_detector.color()
    print("Detected object color:", object_color)
    wait(1000)

    if object_color == Color.RED :
        E=(0,2)
        (fx,fy), now_dir = go()
    if object_color == Color.Blue :
        E=(0,4)
        (fx,fy), now_dir = go()

    return (fx,fy), now_dir

#시작
#초기상태 정의
release_object() #팔열기
print("시작을 기다리는중")
while True :
    if Button.LEFT in ev3.buttons.pressed():
        break
print("시작")
ev3.speaker.beep()

#ministart(2,0)
now_dir = E_d
MAP=MAP123
print("===현재 MAP 출력===")
for r in MAP:
    print(r)
print()

G = [[1 if c == "#" else 0 for c in r] for r in MAP]
H, W = len(G), len(G[0]) 
S=(0,0)
E=(2,0)

path, dist = bfs(S,E)
new_path=new_path_m(path)

show(path, dist)
for i in range(len(new_path)-1):
    (fx,fy), now_dir = move_manhatan(new_path[i], new_path[i+1], now_dir)
print(fx,fy)
#완료 0,0->2,0

if ultra_sensor.distance() < 1000:
    if ultra_sensor.distance() < 300:
        S=(fx,fy)
        E=(4,0)
        (fx,fy), now_dir = go()
        grab_object()
        S=(fx,fy)
        (fx,fy), now_dir = think()
        
    elif ultra_sensor.distance() < 700:
        S=(fx,fy)
        E=(6,0)
        (fx,fy), now_dir = go()
        grab_object()
        (fx,fy), now_dir = think()
    else:
        S=(fx,fy)
        E=(6,0)
        (fx,fy), now_dir = go()
        grab_object()
        (fx,fy), now_dir = think()
else:
    MAP=MAP7_11
    print("===현재 MAP 출력===")
    for r in MAP:
        print(r)
    print()
    G = [[1 if c == "#" else 0 for c in r] for r in MAP]
    H, W = len(G), len(G[0])





#손대기전
# for i in range(3,1,-1):
#     MAP=MAP65
#     G = [[1 if c == "#" else 0 for c in r] for r in MAP]
#     H, W = len(G), len(G[0])
#     S=(0,0)
#     E=(i,1)

#     path, dist = bfs(S,E)
#     print("===현재 MAP 출력===")
#     for r in MAP:
#         print(r)
#     print()
#     show(path, dist)

#     (fx,fy), now_dir = move_manhatan(S, E, now_dir)
#     print("Done:", fx, fy,"dir", now_dir)
#     ev3.speaker.beep()

#     S=(fx,fy) 
#     E=(1,0)

#     path, dist = bfs(S,E)
#     show(path, dist)

#     (fx,fy), now_dir = move_manhatan(S, E, now_dir)
#     print("Done:", fx, fy,"dir", now_dir)
#     ev3.speaker.beep()
# for i in range(3,1,-1):
#     MAP=MAP10_9
#     G = [[1 if c == "#" else 0 for c in r] for r in MAP]
#     H, W = len(G), len(G[0])
#     S=(0,0)
#     E=(i,2)

#     path, dist = bfs(S,E)
#     print("===현재 MAP 출력===")
#     for r in MAP:
#         print(r)
#     print()
#     show(path, dist)

#     (fx,fy), now_dir = move_manhatan(S, E, now_dir)
#     print("Done:", fx, fy,"dir", now_dir)
#     ev3.speaker.beep()

#     S=(fx,fy) 
#     E=(1,0)

#     path, dist = bfs(S,E)
#     show(path, dist)

#     (fx,fy), now_dir = move_manhatan(S, E, now_dir)
#     print("Done:", fx, fy,"dir", now_dir)
#     ev3.speaker.beep()

# #복귀
# S=(fx,fy) 
# E=(0,0)

# path, dist = bfs(S,E)
# show(path, dist)

# (fx,fy), now_dir = move_manhatan(S, E, now_dir)
# print("Done:", fx, fy,"dir", now_dir)
# ev3.speaker.beep()sdfas
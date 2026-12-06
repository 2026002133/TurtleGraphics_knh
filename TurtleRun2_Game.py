# -*- coding: utf-8 -*-

from __future__ import absolute_import, division, print_function, unicode_literals
import turtle as t
import random

ts = t.Turtle()         # 먹이(초록색 동그라미)
ts.shape("circle")
ts.color("green")
ts.speed(0)
ts.up()
ts.goto(0, -200)

start_text = t.Turtle()
start_text.speed(0)
start_text.up()
start_text.hideturtle()
start_text.goto(0, 0)  # 메시지 위치
start_text.write("Press Space to Start", align="center", font=("Arial", 20, "bold"))

enemy_create_delay = 50
start_b = True

enemies = []            # 적 터틀 리스트
enemies_ang = []        # 적 터틀 리스트

score = 0               # 게임 초기 레벨
max_score = 10          # 최대 레벨


# 방향 전환을 위한 키 상태
key_state = {
    "Right": False,
    "Up": False,
    "Left": False,
    "Down": False
}

# 레벨을 표시할 텍스트용 Turtle 객체
score_text = t.Turtle()
score_text.speed(0)
score_text.up()
score_text.hideturtle()

def show_start_message(message):
    start_text.clear()
    start_text.goto(0, 0)  # 화면 중앙에 위치
    start_text.write(message, align="center", font=("Arial", 20, "bold"))

def start():
    global start_b , score
    if start_b:
        start_text.clear()
        play()
        start_b = False
        score = 0
        update_score_display()

def create_enemy():     # 악당 거북이(빨간색)
    enemy = t.Turtle()
    enemy.speed(0)
    enemy.up()
    x_pos = random.randint(-250, 250)
    y_pos = random.randint(-250, 250)
    while t.distance(x_pos,y_pos) < 50:
        x_pos = random.randint(-250, 250)
        y_pos = random.randint(-250, 250)
    enemy.goto(x_pos, y_pos)
    enemy.shape("turtle")
    enemy.color("red")
    enemies.append(enemy)
    enemies_ang.append(random.randint(5,10))

def move_enemies():
    for i, enemy in enumerate(enemies):
        # 주인공 거북이의 위치로 향할 목표 각도 계산
        target_heading = enemy.towards(t.pos())
        current_heading = enemy.heading()

        # 목표 각도와 현재 각도 간의 차이 계산
        angle_diff = target_heading - current_heading

        # 회전 방향에 맞게 angle_diff를 -180도에서 180도 사이로 조정
        if angle_diff > 180:
            angle_diff -= 360  # 반시계방향으로 회전
        elif angle_diff < -180:
            angle_diff += 360  # 시계방향으로 회전

        # 회전할 수 있는 각도는 enemy_ang[i]만큼 제한
        if angle_diff > 0:
            rotation = min(angle_diff, enemies_ang[i])  # 시계방향으로 회전
        else:
            rotation = max(angle_diff, -enemies_ang[i])  # 반시계방향으로 회전

        # 회전 후 앞으로 이동
        enemy.setheading(current_heading + rotation)
        enemy.forward(5+score)

def check_enemies_dis():
    re_b = True
    for enemy in enemies:
        if t.distance(enemy.pos()) <= 20:
            re_b = False
    return re_b

def turn_right():       # 오른쪽으로 방향 전환
    key_state["Right"] = True

def turn_up():          # 위쪽으로 방향 전환
    key_state["Up"] = True

def turn_left():        # 왼쪽으로 방향 전환
    key_state["Left"] = True

def turn_down():        # 아래쪽으로 방향 전환
    key_state["Down"] = True

def stop_right():       # 오른쪽 키 떼기
    key_state["Right"] = False

def stop_up():          # 위쪽 키 떼기
    key_state["Up"] = False

def stop_left():        # 왼쪽 키 떼기
    key_state["Left"] = False

def stop_down():        # 아래쪽 키 떼기
    key_state["Down"] = False

def play():             # 게임 진행 함수
    global enemy_create_delay, start_b, enemies, score
    

    t.forward(10)               # 주인공 거북이가 10만큼 앞으로 이동
    
    enemy_create_delay += 1
    if enemy_create_delay > 50:
        create_enemy()
        enemy_create_delay = 0
    
    move_enemies()

    if t.distance(ts) < 12:     # 주인공과 먹이의 거리가 12보다 작으면
        start_x = random.randint(-230, 230)
        start_y = random.randint(-230, 230)
        ts.goto(start_x, start_y) # 먹이를 다른 곳으로 이동

        # 레벨 업
        if score < max_score:
            score += 1
            update_score_display()

    if check_enemies_dis():
        t.ontimer(play, 50)      # 0.1초 후 play 함수실행(게임 계속)
    else:
        ts.goto(0, -200)
        t.goto(0, 0)
        for enemy in enemies:
            enemy.hideturtle()
        enemies.clear()
        enemy_create_delay = 50
        start_b = True
        show_start_message("Press Space to Restart")

def update_score_display():
    # 레벨 표시 업데이트
    score_text.clear()  # 기존 레벨 텍스트 지우기
    score_text.goto(0, -220)  # 화면 하단 중앙에 위치
    score_text.write(f"score: {score}", align="center", font=("Arial", 16, "bold"))

def check_keys():
    if key_state["Right"]:
        t.setheading(0)
    elif key_state["Up"]:
        t.setheading(90)
    elif key_state["Left"]:
        t.setheading(180)
    elif key_state["Down"]:
        t.setheading(270)
    
    t.ontimer(check_keys, 50)

# 초기 화면 설정
t.setup(500, 500)
t.bgcolor("orange")
t.shape("turtle")
t.speed(0)
t.up()
t.color("white")
t.onkeypress(turn_right, "Right")
t.onkeypress(turn_up, "Up")
t.onkeypress(turn_left, "Left")
t.onkeypress(turn_down, "Down")
t.onkeyrelease(stop_right, "Right")
t.onkeyrelease(stop_up, "Up")
t.onkeyrelease(stop_left, "Left")
t.onkeyrelease(stop_down, "Down")
t.onkeypress(start, "space")

t.listen()

# 주기적으로 키 상태 확인
check_keys()

t.mainloop()

# -*- coding: utf-8 -*-
import turtle as t
import random

CELL = 50
SIZE = CELL * 9
LEFT = -SIZE / 2
TOP = SIZE / 2
MAX_ROUND = 64  # 최대 라운드 (최소 17개의 숫자를 남김)

round_count = 1
score = 0
best_score = 0
row = 0
col = 0
playing = False
answer = []
puzzle = []
user_board = []
remaining = 0


def make_turtle(color):
    pen = t.Turtle()
    pen.speed(0)
    pen.penup()
    pen.hideturtle()
    pen.color(color)
    return pen


def generate_answer():
    # 기본 스도쿠 규칙을 유지하면서 행, 열, 숫자를 무작위로 섞는다.
    groups = [0, 1, 2]
    rows = [g * 3 + r for g in random.sample(groups, 3)
            for r in random.sample(groups, 3)]
    cols = [g * 3 + c for g in random.sample(groups, 3)
            for c in random.sample(groups, 3)]
    numbers = random.sample(range(1, 10), 9)
    return [[numbers[(r * 3 + r // 3 + c) % 9]
             for c in cols] for r in rows]


def generate_puzzle(solution, count):
    # 각 행을 복사하여 정답 배열이 변경되지 않도록 한다.
    result = [line[:] for line in solution]
    for index in random.sample(range(81), count):
        r, c = divmod(index, 9)
        result[r][c] = 0
    return result


def cell_position(r, c):
    return LEFT + (c + 0.5) * CELL, TOP - (r + 0.5) * CELL


def draw_board():
    board.clear()
    for i in range(10):
        board.pensize(3 if i % 3 == 0 else 1)
        # 가로선
        board.goto(LEFT, TOP - i * CELL)
        board.pendown()
        board.goto(LEFT + SIZE, TOP - i * CELL)
        board.penup()
        # 세로선
        board.goto(LEFT + i * CELL, TOP)
        board.pendown()
        board.goto(LEFT + i * CELL, TOP - SIZE)
        board.penup()


def draw_number(r, c, number, pen):
    if number == 0:
        return
    x, y = cell_position(r, c)
    pen.goto(x, y - 15)
    pen.write(str(number), align='center', font=('Arial', 20, 'bold'))


def draw_puzzle():
    given_numbers.clear()
    input_numbers.clear()
    wrong_number.clear()
    for r in range(9):
        for c in range(9):
            draw_number(r, c, puzzle[r][c], given_numbers)


def update_status():
    status.clear()
    status.goto(0, 252)
    status.write(f'Round: {round_count}    Score: {score}    Best: {best_score}',
                 align='center', font=('Arial', 16, 'bold'))
    status.goto(0, 231)
    status.write(f'Empty cells: {remaining}', align='center', font=('Arial', 11, 'normal'))


def show_message(message):
    message_pen.clear()
    message_pen.goto(0, -265)
    message_pen.write(message, align='center', font=('Arial', 13, 'bold'))


def update_position():
    x, y = cell_position(row, col)
    # 선택한 칸에 초록색 테두리를 그린다.
    cursor.clear()
    cursor.goto(x - CELL / 2 + 3, y + CELL / 2 - 3)
    cursor.setheading(0)
    cursor.pendown()
    for _ in range(4):
        cursor.forward(CELL - 6)
        cursor.right(90)
    cursor.penup()
    # 숫자를 가리지 않도록 거북이는 칸의 왼쪽 아래에 배치한다.
    player.goto(x - 16, y - 16)
    screen.update()


def move(dr, dc, heading):
    global row, col
    if not playing:
        return
    row = max(0, min(8, row + dr))
    col = max(0, min(8, col + dc))
    player.setheading(heading)
    update_position()


def move_up():
    move(-1, 0, 90)


def move_down():
    move(1, 0, 270)


def move_left():
    move(0, -1, 180)


def move_right():
    move(0, 1, 0)


def start_round():
    global answer, puzzle, user_board, remaining, row, col, playing
    answer = generate_answer()
    puzzle = generate_puzzle(answer, round_count)
    user_board = [line[:] for line in puzzle]
    remaining = round_count
    row, col = 0, 0
    playing = True
    draw_board()
    draw_puzzle()
    update_status()
    show_message('WASD: Move   |   1-9: Input')
    player.setheading(0)
    player.showturtle()
    update_position()


def start():
    global round_count, score
    if playing:
        return
    round_count = 1
    score = 0
    start_round()


def game_over():
    global playing
    playing = False
    show_message('GAME OVER! Press SPACE to Restart')
    screen.update()


def game_clear():
    global playing, score, best_score
    playing = False
    score = round_count
    best_score = max(best_score, score)
    update_status()
    show_message('ALL ROUNDS CLEAR! Press SPACE to Restart')
    screen.update()


def input_number(number):
    global remaining, round_count, score, best_score
    if not playing:
        return
    # 기본 숫자와 이미 정답을 입력한 칸은 수정하지 않는다.
    if user_board[row][col] != 0:
        return
    if number != answer[row][col]:
        draw_number(row, col, number, wrong_number)
        game_over()
        return
    user_board[row][col] = number
    draw_number(row, col, number, input_numbers)
    remaining -= 1
    if remaining == 0:
        if round_count == MAX_ROUND:
            game_clear()
            return
        score = round_count
        best_score = max(best_score, score)
        round_count += 1
        start_round()
    else:
        update_status()
        screen.update()


def main():
    global screen, board, given_numbers, input_numbers, wrong_number
    global status, message_pen, cursor, player
    screen = t.Screen()
    screen.setup(560, 620)
    screen.title('Turtle Sudoku')
    screen.bgcolor('white')
    screen.tracer(0)

    board = make_turtle('black')
    given_numbers = make_turtle('black')
    input_numbers = make_turtle('blue')
    wrong_number = make_turtle('red')
    status = make_turtle('black')
    message_pen = make_turtle('black')
    cursor = make_turtle('green')
    cursor.pensize(2)
    player = make_turtle('green')
    player.shape('turtle')
    player.shapesize(0.55, 0.55)

    draw_board()
    show_message('Press SPACE to Start')
    screen.onkeypress(start, 'space')
    for key, handler in [('w', move_up), ('a', move_left),
                         ('s', move_down), ('d', move_right)]:
        screen.onkeypress(handler, key)
        screen.onkeypress(handler, key.upper())
    for number in range(1, 10):
        screen.onkeypress(lambda n=number: input_number(n), str(number))
    screen.listen()
    screen.update()
    screen.mainloop()


if __name__ == '__main__':
    main()

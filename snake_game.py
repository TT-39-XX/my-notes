# -*- coding: utf-8 -*-
"""
贪吃蛇游戏（Snake Game）—— Python 标准库版
============================================
用 Python 自带的 turtle 库编写，不需要安装任何第三方库，装了 Python 3 就能玩。

【怎么玩】
  - 运行：在终端输入 python snake_game.py，或直接双击本文件
  - 控制：方向键 或 W/A/S/D
  - 目标：吃到红色食物得分，撞墙或咬到自己就结束，按 R 重新开始

【适合学习的地方】
  - 用"列表 + 头插尾删"表示蛇的移动和增长（和 pygame 版思路一致）
  - 用方向向量 (dx, dy) 控制移动
  - 用 screen.ontimer 做游戏循环
"""

import turtle
import random

# ============================================================
# 1. 游戏配置（改这些数字就能调整游戏）
# ============================================================
CELL = 20       # 每个小格子的边长（像素）
GRID = 20       # 棋盘是 20 × 20 格
SPEED = 150     # 蛇每步的间隔（毫秒），数字越小越快

# ============================================================
# 2. 创建画布
# ============================================================
screen = turtle.Screen()
screen.title('贪吃蛇 Snake')
screen.bgcolor('#202020')
screen.setup(width=GRID * CELL + 60, height=GRID * CELL + 60)
screen.tracer(0)   # 关掉自动刷新，改由我们手动 screen.update()，动画更流畅

# ============================================================
# 3. 游戏数据
# ============================================================
# 蛇身：格子坐标列表，第 0 个元素是蛇头。初始 3 节，朝右排成一列
snake = [(0, 0), (-1, 0), (-2, 0)]
# 方向：用 (x, y) 向量表示，(1,0) 右、(-1,0) 左、(0,1) 上、(0,-1) 下
direction = (1, 0)
next_direction = (1, 0)      # 按键先存这里，下一步才生效（防止一帧内掉头）
food = (0, 0)                # 食物的格子坐标
score = 0                    # 分数
game_over = False            # 游戏是否结束

# ============================================================
# 4. 创建画蛇和食物的"画笔"（其实是海龟）
# ============================================================
def make_sprite(color, shape='square'):
    """造一个小方块精灵，用来画蛇身或食物"""
    t = turtle.Turtle()
    t.shape(shape)
    t.color(color)
    t.penup()       # 移动时不要画线
    t.speed(0)      # 最快
    return t


snake_sprites = []                      # 蛇身对应的精灵列表（多退少补）
food_sprite = make_sprite('red', 'circle')   # 食物画成红色圆形

# 专门写分数的画笔
score_pen = turtle.Turtle()
score_pen.hideturtle()
score_pen.penup()
score_pen.color('white')

# ============================================================
# 5. 工具函数
# ============================================================
def to_pixel(cell):
    """把格子坐标 (x, y) 换成屏幕像素坐标
       棋盘中心是 (0,0)，所以格子 -10 对应最左边"""
    x, y = cell
    return (x * CELL, y * CELL)


def spawn_food():
    """在空格子上随机放一个食物"""
    global food
    while True:
        x = random.randint(-GRID // 2 + 1, GRID // 2 - 1)
        y = random.randint(-GRID // 2 + 1, GRID // 2 - 1)
        if (x, y) not in snake:      # 不能生成在蛇身上
            food = (x, y)
            break


def draw():
    """把当前状态画到屏幕上"""
    # 该有几节蛇，就保证有几个精灵（多退少补）
    while len(snake_sprites) < len(snake):
        snake_sprites.append(make_sprite('green'))
    while len(snake_sprites) > len(snake):
        snake_sprites.pop().hideturtle()

    # 把每一节放到对应位置；蛇头颜色加深以便区分
    for i, (seg, sprite) in enumerate(zip(snake, snake_sprites)):
        sprite.goto(to_pixel(seg))
        sprite.color('lime' if i == 0 else 'green')

    food_sprite.goto(to_pixel(food))

    # 写分数
    score_pen.clear()
    score_pen.goto(0, GRID * CELL // 2 + 5)
    score_pen.write('得分: {}'.format(score), align='center',
                    font=('Arial', 16, 'normal'))
    screen.update()

# ============================================================
# 6. 核心逻辑：每走一步做什么
# ============================================================
def step():
    global direction, score, game_over

    if game_over:
        return

    direction = next_direction              # 应用玩家按下的方向
    head_x, head_y = snake[0]
    new_head = (head_x + direction[0], head_y + direction[1])

    # --- 死亡判定 1：撞墙 ---
    limit = GRID // 2 - 1
    if abs(new_head[0]) > limit or abs(new_head[1]) > limit:
        end_game()
        return

    # --- 死亡判定 2：咬到自己 ---
    if new_head in snake:
        end_game()
        return

    # --- 移动：头插进去 ---
    snake.insert(0, new_head)

    # --- 吃食物：吃到就不删尾巴（变长），没吃到就删（长度不变）---
    if new_head == food:
        score += 1
        spawn_food()
    else:
        snake.pop()

    draw()
    screen.ontimer(step, SPEED)   # 预约下一步，形成循环


def end_game():
    """结束游戏，显示最终分数"""
    global game_over
    game_over = True
    score_pen.goto(0, 0)
    score_pen.write('游戏结束！', align='center', font=('Arial', 24, 'bold'))
    score_pen.goto(0, -40)
    score_pen.write('最终得分: {}  （按 R 重开）'.format(score),
                    align='center', font=('Arial', 16, 'normal'))
    screen.update()

# ============================================================
# 7. 键盘控制
# ============================================================
def turn(dx, dy):
    """改变方向，但不允许直接掉头"""
    global next_direction
    # 如果新方向正好是当前的反方向，就忽略（防止自杀式掉头）
    if (dx, dy) != (-direction[0], -direction[1]):
        next_direction = (dx, dy)


def restart():
    """按 R 重新开始"""
    global snake, direction, next_direction, score, game_over
    snake = [(0, 0), (-1, 0), (-2, 0)]
    direction = next_direction = (1, 0)
    score = 0
    game_over = False
    spawn_food()
    score_pen.clear()
    draw()
    step()

screen.onkey(lambda: turn(0, 1), 'Up')       # 上
screen.onkey(lambda: turn(0, -1), 'Down')    # 下
screen.onkey(lambda: turn(-1, 0), 'Left')    # 左
screen.onkey(lambda: turn(1, 0), 'Right')    # 右
screen.onkey(lambda: turn(0, 1), 'w')        # WASD 同样支持
screen.onkey(lambda: turn(0, -1), 's')
screen.onkey(lambda: turn(-1, 0), 'a')
screen.onkey(lambda: turn(1, 0), 'd')
screen.onkey(restart, 'r')                   # 重开
screen.listen()

# ============================================================
# 8. 启动游戏
# ============================================================
spawn_food()
draw()
step()          # 开始第一步，之后靠 ontimer 自己循环
turtle.done()   # 保持窗口打开

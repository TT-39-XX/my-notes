# -*- coding: utf-8 -*-
"""
贪吃蛇游戏（Snake Game）—— Pygame 版
======================================
用 Python + pygame 编写的经典贪吃蛇，带详细中文注释，适合新手学习。

【运行前准备】（只需做一次）
  - 安装 pygame：在命令行输入  python -m pip install pygame
  - 注意：必须用"真正的 Python"运行，不要用微软商店的占位符
    （如果输入 python 报错 "Python was not found"，见 README 说明）

【怎么玩】
  - 运行：在项目文件夹打开命令行，输入  python snake_game.py
  - 控制：方向键 或 W/A/S/D
  - 目标：吃到红色食物得分，撞墙或咬到自己就结束，按 R 重新开始

【代码结构】
  1. 配置 → 2. 初始化 → 3. 游戏状态 → 4. 辅助函数 → 5. 主循环 → 6. 启动
"""

import pygame      # 游戏主库：窗口、绘图、事件
import sys         # 退出程序
import random      # 随机生成食物

# ============================================================
# 1. 游戏配置（改这些数字就能调整游戏）
# ============================================================
CELL = 20          # 每个格子的边长（像素）
GRID = 20          # 棋盘是 20 × 20 格
WINDOW = GRID * CELL   # 窗口边长 = 400 像素
SPEED = 6          # 每秒移动步数（数字越大越快；新手建议 5-8）

# 颜色（R, G, B）
BG = (32, 32, 32)             # 背景：深灰
SNAKE_HEAD = (150, 255, 150)  # 蛇头：亮绿
SNAKE_BODY = (60, 200, 60)    # 蛇身：绿色
FOOD = (240, 70, 70)          # 食物：红色
TEXT = (255, 255, 255)        # 文字：白色

# ============================================================
# 2. 初始化 pygame 与窗口
# ============================================================
pygame.init()
screen = pygame.display.set_mode((WINDOW, WINDOW + 30))  # 顶部留 30px 显示分数
pygame.display.set_caption('贪吃蛇 Snake')
clock = pygame.time.Clock()      # 控制帧率
# 用系统微软雅黑字体文件渲染中文（pygame 的内置字体不支持中文）
font = pygame.font.Font(r'C:\Windows\Fonts\msyh.ttc', 20)

# ============================================================
# 3. 游戏状态（用格子坐标表示，第 0 个元素是蛇头）
# ============================================================
def spawn_food(snake):
    """在空格子上随机放一个食物"""
    while True:
        x = random.randint(-GRID // 2 + 1, GRID // 2 - 1)
        y = random.randint(-GRID // 2 + 1, GRID // 2 - 1)
        if (x, y) not in snake:
            return (x, y)


def reset():
    """重置到初始状态，返回所有游戏变量"""
    snake = [(0, 0), (-1, 0), (-2, 0)]   # 初始 3 节，朝右
    direction = (1, 0)                   # 当前方向：右
    next_direction = (1, 0)              # 按键缓冲（防止一帧内掉头）
    score = 0
    food = spawn_food(snake)
    return snake, direction, next_direction, score, food


snake, direction, next_direction, score, food = reset()
game_over = False

# ============================================================
# 4. 辅助函数
# ============================================================
def to_pixel(cell):
    """格子坐标 → 屏幕像素坐标（棋盘中心为窗口中心）"""
    x, y = cell
    return (WINDOW // 2 + x * CELL - CELL // 2,
            WINDOW // 2 + y * CELL - CELL // 2)


def draw():
    """把当前状态画到屏幕上"""
    screen.fill(BG)
    # 画蛇：第 0 节是头，颜色更亮
    for i, seg in enumerate(snake):
        px, py = to_pixel(seg)
        color = SNAKE_HEAD if i == 0 else SNAKE_BODY
        pygame.draw.rect(screen, color, (px, py, CELL - 2, CELL - 2))
    # 画食物（红色圆点）
    fx, fy = to_pixel(food)
    pygame.draw.circle(screen, FOOD, (fx + CELL // 2, fy + CELL // 2), CELL // 2 - 2)
    # 画状态栏（窗口顶部区域）——显示分数和当前方向，便于确认按键是否生效
    dir_name = {(1, 0): '右', (-1, 0): '左', (0, 1): '下', (0, -1): '上'}.get(direction, '?')
    if game_over:
        msg = '游戏结束！得分: {}   |   按方向键或 R 重新开始'.format(score)
    else:
        msg = '得分: {}   当前方向: {}   |   方向键/WASD 控制'.format(score, dir_name)
    img = font.render(msg, True, TEXT)
    screen.blit(img, (10, 6))
    pygame.display.update()

# ============================================================
# 5. 主循环
# ============================================================
running = True
while running:
    clock.tick(SPEED)   # 控制速度：每秒循环 SPEED 次

    # --- 处理事件 ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            # 游戏结束后，按任意方向键或 R 都能重新开始
            if game_over and event.key in (
                    pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT,
                    ord('w'), ord('a'), ord('s'), ord('d'), ord('r')):
                snake, direction, next_direction, score, food = reset()
                game_over = False

            if event.key in (pygame.K_UP, ord('w')):
                next_direction = (0, -1)    # 上（屏幕 y 减小）
            elif event.key in (pygame.K_DOWN, ord('s')):
                next_direction = (0, 1)     # 下（屏幕 y 增大）
            elif event.key in (pygame.K_LEFT, ord('a')):
                next_direction = (-1, 0)    # 左
            elif event.key in (pygame.K_RIGHT, ord('d')):
                next_direction = (1, 0)     # 右

    if not game_over:
        # --- 防掉头：新方向不能是当前方向的反方向 ---
        if next_direction != (-direction[0], -direction[1]):
            direction = next_direction

        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        # --- 死亡判定：撞墙 或 咬到自己 ---
        limit = GRID // 2 - 1
        if abs(new_head[0]) > limit or abs(new_head[1]) > limit or new_head in snake:
            game_over = True
        else:
            # --- 移动：头插进去 ---
            snake.insert(0, new_head)
            # --- 吃食物：吃到就不删尾巴（变长），没吃到就删 ---
            if new_head == food:
                score += 1
                food = spawn_food(snake)
            else:
                snake.pop()

    draw()

pygame.quit()
sys.exit()

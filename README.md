# my-notes

个人笔记仓库，用于记录和整理日常学习笔记、技术总结与各种想法。

## 关于本仓库

- **用途**：集中存放个人笔记，方便查阅、版本管理与跨设备同步。
- **形式**：以 Markdown 文件为主，纯文本、易阅读、便于编辑。
- **托管**：[GitHub](https://github.com/TT-39-XX/my-notes)

## 内容范围

- 学习笔记：读书、课程、技术文档的学习摘录与总结
- 技术记录：问题排查、配置方法、代码片段、工具使用心得
- 日常想法：随笔、清单、计划与复盘

## 使用方式

- 新增笔记：创建 `.md` 文件，文件名尽量清晰地表达主题。
- 建议一篇笔记一个文件，按主题逐步建立目录分类。
- 修改后提交并推送到 `main` 分支，保持线上与本地同步。

## Git 常用命令

仓库信息：本地目录 `D:\GITHUB\ｍy-notes`（首字母为全角字符 `ｍ`），分支 `main`，远程 `https://github.com/TT-39-XX/my-notes.git`。

### 日常提交（最常用）

```bash
cd "D:/GITHUB/ｍy-notes"       # 进入仓库

git status                     # 查看改了哪些文件
git add .                      # 把所有改动放入暂存区
git commit -m "说明改了什么"    # 生成一个提交
git push                       # 推送到 GitHub
```

### 查看与对比

```bash
git status                     # 当前改动状态
git diff                       # 未暂存的改动内容
git diff --cached              # 已暂存、即将提交的内容
git log --oneline              # 简洁的提交历史
```

### 撤销操作

```bash
git restore 文件名              # 撤销工作区某文件的修改
git restore --staged 文件名     # 把文件从暂存区移回工作区
git commit --amend -m "新说明"  # 修改上一个提交的说明（未推送时）
git revert 提交号               # 撤销某个已提交改动（安全，生成新提交）
```

注意：`git reset --hard` 会丢弃所有未提交改动，使用前请确认不再需要。

### 同步远程

```bash
git pull                       # 拉取远程最新内容并合并到本地
git fetch                      # 只下载远程更新，不自动合并
```

建议每次开始编辑前先 `git pull`，可避免推送时产生冲突。

### 已知问题

在 Windows 上执行 `git push` 若遇到证书吊销检查失败（`CRYPT_E_NO_REVOCATION_CHECK`），用以下命令代替：

```bash
GIT_SSL_NO_VERIFY=true git -c http.sslBackend=openssl push
```

## 贪吃蛇游戏

[`snake_game.py`](snake_game.py) 是一个用 Python + `pygame` 编写的贪吃蛇游戏，代码带详细中文注释，适合边玩边学。

**运行前准备**：

```bash
python -m pip install pygame    # 安装 pygame（只需一次）
```

**运行（最简单）**：直接**双击 [`启动游戏.bat`](启动游戏.bat)** 即可，会自动定位到本文件夹并用正确的 Python 启动游戏。关闭游戏窗口后再按任意键关闭黑窗口。

**运行（命令行）**：在项目文件夹打开命令行，输入

```bash
python snake_game.py
```

如果 `python` 报错，用完整路径（见下方"常见问题"）。

**操作**：先切换到**英文输入法**（中文输入法会拦截方向键），再用方向键或 `W/A/S/D` 控制方向，吃到红色食物得分，撞墙或咬到自己是游戏结束，按 `R` 重新开始。

**学习要点**：蛇身用列表表示（头在第 0 位）、每帧"头插尾删"实现移动与增长、方向缓冲防止掉头、主循环驱动游戏。

### 常见问题：提示 "Python was not found"

如果运行 `python` 时报下面这个错：

```
Python was not found; run without arguments to install from the Microsoft Store...
```

原因是 Windows 的 `python` 命令被微软商店的**占位符**拦截了，没指向真正的 Python。两种解决办法：

**办法一（推荐）：用完整路径运行**

```bash
"C:\Users\21259\.workbuddy\binaries\python\versions\3.13.12\python.exe" snake_game.py
```

**办法二：安装官方 Python**

到 [python.org/downloads](https://www.python.org/downloads/) 下载安装，安装时**勾选 "Add Python to PATH"**，装完重新打开命令行即可直接用 `python`。


## 维护

本仓库由个人维护，内容随学习和实践持续更新；目录结构会随着笔记积累逐步整理完善。

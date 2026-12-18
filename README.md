# MicroPython ToolBox
# MicroPython 工具箱

> A local interactive MicroPython runtime and debugging tool built on **WebAssembly** and **WebSerial**. It is also an extensible multi-purpose toolbox with custom example and knowledge-base libraries, file and HTTP modes, and automatic MicroPython kernel updates. At its simplest, a single `index.html` file is enough.  
> 基于 **WebAssembly** 与 **WebSerial** 的本地 MicroPython 交互式运行环境与调试工具，也是一个可扩展的多功能 MicroPython 工具箱：支持自定义示例库与知识库，支持文件模式与 HTTP 模式，并可自动更新 MicroPython 内核。极简的情况下，只需要一个 `index.html` 文件。

![License](https://img.shields.io/badge/license-MIT-orange.svg) ![Version](https://img.shields.io/badge/version-v2.20.236-brightgreen.svg) ![AI](https://img.shields.io/badge/AI-WorkBuddy-00CC9F) ![Kernel](https://img.shields.io/badge/MicroPython-black.svg?logo=micropython) [![github](https://img.shields.io/badge/github-black?logo=github)](https://github.com/shaoziyang/MicroPythonPlayground) [![gitee](https://img.shields.io/badge/gitee-red?logo=gitee)](https://gitee.com/shaoziyang/MicroPythonPlayground)

## Table of Contents
## 目录

- [Main Features](#main-features)  
  [主要功能](#main-features)
- [File List](#file-list)  
  [文件清单](#file-list)
- [Usage](#usage)  
  [使用说明](#usage)
  - [File Mode](#file-mode)  
    [文件模式](#file-mode)
  - [HTTP Mode](#http-mode)  
    [HTTP 模式](#http-mode)
  - [REPL / Terminal](#repl--terminal)  
    [REPL / 终端](#repl--terminal)
  - [Kernel File System](#kernel-file-system)  
    [内核文件系统](#kernel-file-system)
  - [wasm File System Persistence](#wasm-file-system-persistence)  
    [wasm 文件系统持久化](#wasm-file-system-persistence)
  - [Multi-file Editor and File List](#multi-file-editor-and-file-list)  
    [多文件编辑器与文件列表](#multi-file-editor-and-file-list)
- [Toolbox](#toolbox)  
  [工具箱](#toolbox)
  - [Auto-copy Results on Click](#auto-copy-results-on-click)  
    [点击结果自动复制](#auto-copy-results-on-click)
- [Example Library](#example-library)  
  [示例库](#example-library)
  - [Built-in Examples](#built-in-examples)  
    [内置示例程序](#built-in-examples)
- [Knowledge Base](#knowledge-base)  
  [知识库](#knowledge-base)
- [Data Import / Export](#data-import--export)  
  [数据导入 / 导出](#data-import--export)
- [Context Menu](#context-menu)  
  [右键菜单](#context-menu)
- [Keyboard Shortcuts](#keyboard-shortcuts)  
  [快捷键](#keyboard-shortcuts)
- [Updating](#updating)  
  [更新方式](#updating)
- [Snake and Easter Eggs](#snake-and-easter-eggs)  
  [贪吃蛇和彩蛋](#snake-and-easter-eggs)
- [WorkBuddy Development History](#workbuddy-development-history)  
  [WorkBuddy 开发过程](#workbuddy-development-history)
  - [Design Principles](#design-principles)  
    [设计取向](#design-principles)
  - [Version Numbering](#version-numbering)  
    [版本号规则](#version-numbering)
- [Credits](#credits)  
  [鸣谢](#credits)
- [Project Home](#project-home)  
  [项目主页](#project-home)
- [Online Demo](#online-demo)  
  [在线演示](#在线演示)

---

## Main Features
## 主要功能

| Feature<br>功能              | Description<br>说明                                                                                                                                                                                          |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Editor**<br>**编辑器**            | Python syntax highlighting, light/dark themes; **multi-file tab editing**, run the current file<br>Python 语法高亮，亮/暗双主题；**多文件标签页**编辑，运行当前文件                                                                                                      |
| **File List**<br>**文件列表**        | wasm/device file system next to the editor: create files/folders, open, edit, save, delete<br>编辑器左侧显示 wasm/设备文件系统，可新建文件/文件夹、打开、修改、保存、删除                                                                                                           |
| **REPL**             | Interactive input, expression echo, `Tab` completion and `Ctrl+D` soft reset<br>支持交互输入、表达式回显、`Tab` 补全与 `Ctrl+D` 软复位                                                                                                                         |
| **WebSerial**        | Connect a real board over the browser serial port: run in REPL, upload/download files, browse the on-board file system<br>通过浏览器串口连接真实设备：在 REPL 执行、文件列表中上传、下载、浏览板载文件系统                                                                               |
| **Examples**<br>**示例**         | Many ready-to-run examples in multiple categories, open with one click<br>内置多个分类的多个示例程序，点击示例打开                                                                                                                               |
| **Quick Links**<br>**常用链接**      | Shortcuts to the official MicroPython site, docs, firmware and the Chinese community<br>内置 MicroPython 官方/文档/固件/中文社区等快捷入口                                                                                                                 |
| **Kernel Update**<br>**内核更新**    | Check and update the kernel; PHP proxy can pull from multiple CDNs<br>检查并更新内核，支持 PHP 从多 CDN 更新                                                                                                                                   |
| **Knowledge Base**<br>**知识库**   | A dedicated tab with an offline question bank, scoring and hints<br>独立「知识库」标签页：离线题库问答、积分与提示                                                                                                                                     |
| **Toolbox**<br>**工具箱**          | Radix conversion (integers/floats, 2–36), CRC-4~128, 10 checksums, time (multi-format conversion, lunar calendar/solar terms, details, dual time difference), units (24 categories with sub-classes)<br>包含进制转换（整数/浮点、2–36 互转）、校验（CRC-4~128、10 种校验和）、时间（多格式互转、农历/节气、详细时间信息、双时间差）、单位（24 大类、含子类的相互换算） |
| **Data Persistence**<br>**数据持久化** | Code, theme, layout, wasm file system, parameters and records are saved to localStorage and reloaded automatically<br>代码、主题与布局、wasm 文件系统、各种参数与记录等自动保存到 localStorage，自动重载                                                                                   |
| **Multilingual**<br>**多语言**     | Multiple display languages<br>支持多种语言显示                                                                                                                                                                           |
| **Dual-source Mode**<br>**双核模式** | External kernel, knowledge base and examples are preferred; built-in data is used automatically when they are missing. The built-in kernel, knowledge base and examples can be updated in-page<br>优先使用外部内核、知识库、示例库，如果未找到自动使用内置数据。用户可更新内置内核、知识库、示例库       |
| **Easter Egg**<br>**彩蛋**       | A little surprise in the info box, waiting for you to discover<br>信息框里的小惊喜，等你来发现                                                                                                                                       |

---

## File List
## 文件清单

The project can be deployed as a whole or used as just the main page (the kernel is embedded, so it works offline; the other files only update content). At its simplest, a single `index.html` already covers most features.  
项目既能整体部署，也能单独使用主页面（内核已内嵌，离线可用；其余文件只用于更新内容），极简情况下一个 `index.html` 文件已经包含了绝大部分功能。

Only the entry point and documentation stay in the root; scripts and data live in their own directories.  
根目录只留入口与文档，脚本与数据分目录存放。

| File / Directory<br>文件 / 目录                   | Purpose<br>作用                                                                                               | Required?<br>是否必需                                    |
| ---------------------------------- | ----------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| `index.html`                       | Main page (editor / file manager / REPL / knowledge base / toolbox / easter egg, **embedded kernel**)<br>主页面（编辑器 / 文件管理 / REPL / 知识库 / 工具箱 / 彩蛋，**内嵌内核**） | ✅ Required (works as a single file)<br>✅ 必需（单文件即可用）          |
| `update.php`                       | Server-side update proxy and PHP version probe<br>服务端更新代理与 PHP 版本探测                                                        | Optional, for PHP hosting<br>可选，PHP 环境用                    |
| `icon-dark.ico` / `icon-light.ico` | Icons for dark/light themes<br>明暗主题图标                                                                           | Optional<br>可选                                     |
| `js/micropython.mjs`               | Kernel ESM glue (loaded directly in HTTP mode; also the kernel source for `build.py`)<br>内核 ESM 胶水层（HTTP 模式直接加载，也是 `build.py` 的内核来源）                 | Optional (falls back to the embedded kernel)<br>可选（缺失则用内嵌内核） |
| `js/micropython.wasm`              | MicroPython WebAssembly kernel binary (same as above)<br>MicroPython 内核 WebAssembly 二进制（同上）                                                 | Optional (falls back to the embedded kernel)<br>可选（缺失则用内嵌内核） |
| `js/mpy_examples.js`               | Default example library<br>默认示例库                                                                               | Optional (falls back to built-in examples)<br>可选（缺失则用内置示例库）   |
| `js/mpy_examples.en.js`            | English example library (used in English mode)<br>英文示例库（英文模式使用）                                                        | Optional<br>可选                                     |
| `js/KnowledgeBase.js`              | Default question bank<br>默认题库数据                                                                                 | Optional (falls back to the built-in bank)<br>可选（缺失则用内置题库）   |
| `js/KnowledgeBase.en.js`           | English question bank (used in English mode)<br>英文题库数据（英文模式使用）                                                          | Optional<br>可选                                     |
| `data/build.py`                    | Builder: embeds the kernel, examples and built-in question bank into `index.html`<br>构建工具：把内核、示例库、内置题库写进 `index.html`                     | Development only<br>开发用                             |
| `data/convert.py`                  | Converter: turns Markdown example/question sources into the corresponding `.js` files<br>构建工具：把用户示例库、内置题库转换为相应 `js` 文件                 | Development only<br>开发用                             |
| `data/mpy_examples.md`             | Built in Chinese example library source<br>内置中文示例库源文件                                                                        | Build time<br>构建用                                   |
| `data/mpy_examples_en.md`          | Built in English example library source<br>英文示例库源文件                                                                        | Build time<br>构建用                                   |
| `data/micropython_kbcn_200.md`            | Built in Chinese question bank source<br>内置中文题库源文件                                                                          | Build time<br>构建用                                   |
| `data/micropython_kben_200.md`         | Built in English question bank source<br>内置英文题库源文件                                                                          | Build time<br>构建用                                   |
| `data/micropython_kbcn_1376.md`            | Chinese question bank source<br>中文题库源文件                                                                          | Build time<br>构建用                                   |
| `data/micropython_kben_1350.md`         | English question bank source<br>英文题库源文件                                                                          | Build time<br>构建用                                   |

> **Single-file distribution**: after running `build.py`, `index.html` already contains the kernel, examples and built-in question bank. Dropping just that one file on a static host (or double-clicking it) gives you the full experience; the other files only serve to update the content.  
> **单文件分发**：运行过 `build.py` 之后，`index.html` 里已经内嵌了内核、示例库与内置题库。此时只把 `index.html` 一个文件丢到静态托管（或直接双击打开）就能完整使用，其余文件都只用于「更新内容」。

> The icons are inlined into the page as data URIs, so they display correctly even without the `.ico` files.  
> 图标已同时以 data URI 内联进主页面，因此即使不拷贝 `.ico` 文件，图标也能正常显示。

---

## Usage
## 使用说明

### File Mode
### 文件模式

Double-click `index.html` to run offline, no network needed.  
直接双击 `index.html` 即可离线运行，无需联网。

- The kernel is **embedded in the HTML**; a single HTML file is enough.  
  内核**内嵌在 HTML 里**，单个 HTML 文件即可运行。

### HTTP Mode
### HTTP 模式

Put the required files in any static server directory and open `index.html`.  
把必要文件放到任意静态服务器目录，访问 `index.html` 即可。

- The kernel is first loaded through a `module Worker` and dynamic `import()` of `js/micropython.mjs` and `js/micropython.wasm`, which runs more smoothly; when these files are missing it falls back to the **embedded kernel**. External `micropython.bundle.js` is no longer supported.  
  内核优先通过 `module Worker` + 动态 `import()` 加载 `js/micropython.mjs` 与 `js/micropython.wasm`，运行更流畅；这两个文件不存在时自动回退到**内嵌内核**。不再支持外置 `micropython.bundle.js`。
- On a **PHP host** (with `update.php`), the server-side proxy can fetch the latest kernel files from multiple CDNs.  
  部署在 **PHP 环境**（保留 `update.php`），可使用服务端更新代理：由 PHP 从多 CDN 抓取最新内核文件。

### REPL / Terminal
### REPL / 终端

The **REPL** / **terminal** is compatible with MicroPython's functions, usage habits and shortcuts, and command history is persisted automatically.  
**REPL** / **终端** 兼容 micropython 的功能、使用习惯和快捷键，历史命令自动持久化保存。

### Kernel File System
### 内核文件系统

The page uses the MicroPython kernel file system root **`/`** as its working directory. At startup it creates `/flash` and `/lib` and adds both to `sys.path` (in both Worker and main-thread modes), so modules placed there can be imported directly:  
页面默认把 MicroPython 内核文件系统的**根目录 `/`** 作为工作根目录。内核启动后会自动创建 `/flash` 与 `/lib` 两个用户目录，并将二者加入 `sys.path`（Worker 与主线程两种模式均已覆盖），因此可以直接 `import` 放进这两个目录的模块：

```python
import os, sys
print(os.listdir('/'))             # ['flash', 'lib', ...]
print(sys.path)                    # ['', '.frozen', '/lib', '/flash', ...]
open('/lib/mymod.py', 'w').write('VALUE = 42')

import mymod
print(mymod.VALUE)                 # 42
```

The file list shows `/` by default; you can enter any subdirectory or **create files/folders directly at the root**. The kernel's virtual or temporary directories `/tmp`, `/home`, `/dev` and `/proc` are **hidden** (they are not usable); other levels are unaffected.  
文件列表默认展示根目录 `/`，可逐级进入任意子目录，也可在**根目录直接新建文件 / 文件夹**。内核自带的 `tmp` / `home` / `dev` / `proc` 四个虚拟或临时目录**被隐藏**（它们无法直接使用），其他层级不受影响。

### wasm File System Persistence
### wasm 文件系统持久化

The entire kernel file system is serialized to localStorage (`mp_flash_fs`) — covering `/`, `/flash`, `/lib` and everything created inside, excluding virtual/temporary directories such as `/dev`, `/proc`, `/tmp` and `/home`. It is restored after a reload or a kernel reset:  
整个内核文件系统会被序列化到 localStorage（`mp_flash_fs`）—— 涵盖 `/`、`/flash`、`/lib` 及其中新建的文件 / 文件夹，仅排除 `/dev`、`/proc`、`/tmp`、`/home` 等虚拟与临时目录。重载页面或点「重置内核」后自动恢复：

```python
import os
os.mkdir('/data')
open('/data/a.txt', 'w').write('hello')
open('/flash/b.bin', 'wb').write(bytes([0, 1, 255]))
print(os.listdir('/data'))
```

- If localStorage quota is insufficient, the terminal prints a warning.  
  若 localStorage 配额不足，终端会给出警告。

### Multi-file Editor and File List
### 多文件编辑器与文件列表

- **Auto-run on startup**: if `/flash/main.py` exists and is non-empty, it runs automatically after the page loads or the kernel is rebuilt.  
  **启动自动运行**：若 `/flash/main.py` 存在且非空，页面加载 / 重建内核后会自动执行它。
- **File list**: shows the current directory; click a folder to enter and `←` at the top-left to go back.  
  **文件列表**：显示当前目录内容，点击文件夹进入、左上角 `←` 返回上级。
- **Context menu**: create file/folder, rename, delete, properties (size / modification time), download. The `×` next to a file list item deletes the file / folder directly.  
  **鼠标右键**菜单：新建文件/文件夹、改名、删除、属性（大小 / 修改时间）、下载。文件列表项右侧的 `×` 可直接删除文件 / 文件夹。
- The editor supports multiple file tabs; `●` on a tab means unsaved. A **save button** follows the file name — clickable after a change, greyed out when unchanged, equivalent to `Ctrl/⌘ + S`.  
  编辑器支持多文件标签页，标签上的 `●` 表示未保存；文件名后紧跟**保存按钮**，在改动后可点、未修改时置灰，等价于 `Ctrl/⌘ + S`。
- Clicking an example opens its code in **`/flash/demo.py`** (one shared document, no pile-up of new tabs).  
  点击示例菜单会统一在 **`/flash/demo.py`** 中打开示例代码（复用同一文档，不会反复新建文件造成标签堆积）。
- **Code assistant**: press `Alt + /` or `Ctrl/⌘ + Space` in the editor to open the template overlay, keep typing to filter by key or Chinese name, use `↑↓` to select and `Tab` / `Enter` to insert.  
  **代码助手**：编辑器内按 `Alt + /` 或 `Ctrl/⌘ + Space` 唤出模板浮层，继续输入关键字过滤（键名/中文名均可），`↑↓` 选择、`Tab` / `回车` 插入。

---

## Example Library
## 示例库

The example library uses a two-level "category → example" menu; its data is separate from the page and can be replaced as a whole.  
示例库使用「分类 → 示例」两级菜单，数据与页面分离，可整体替换。

- **Built-in examples (bilingual)**: 15 categories and 104 ready-to-run examples are embedded. Chinese lives in `BUILTIN_SAMPLE_GROUPS`, English in `BUILTIN_SAMPLE_GROUPS_EN` — they switch with the UI language, so the right examples are available even without external files.  
  **内置示例库（中英双语）**：已内置 15 个分类、104 个可直接运行的示例。中文写在 `index.html` 的 `BUILTIN_SAMPLE_GROUPS`，英文写在 `BUILTIN_SAMPLE_GROUPS_EN`——随界面语言自动切换，**缺少外部文件时也能按语言给出对应示例**，无需再手动换文件。
- **External example library (recommended)**: put `mpy_examples.js` in `js/`; it is loaded first and **completely overrides** the built-in library.  
  **外部示例库（推荐）**：把 `mpy_examples.js` 放到 `js/` 目录，页面启动时会优先载入它并**整体覆盖**内置示例。
- **Priority**: external `js/mpy_examples.js` > built-in library (the language-specific built-in library). Without an external file, Chinese UI uses the Chinese library and English UI the English one; switching languages swaps libraries instantly and keeps the current category.  
  **优先级**：外部 `js/mpy_examples.js` > 内置库（按界面语言取对应语言的内置库）。没有外部文件时，界面语言为中文用中文内置库、为英文用英文内置库，切换语言即时换库并保留当前分类。

### Built-in Examples
### 内置示例程序

Pick a category in the toolbar's "Example Category" drop-down, then an example in the "Example" drop-down to open it in a **new file**. There are **15 categories and 100+ examples**:  
点击工具栏「示例类别」下拉框选择分类，再从「示例」下拉框选择具体程序，即可在**新建文件**中打开示例。共 **15 类、100+ 示例**：

- **Basics** — variables, loops, functions, classes, exceptions  
  **语法基础** — 变量、循环、函数、类、异常
- **Math and Time** — advanced math, pi, fractals, time/cmath, ticks timing  
  **数学与时间** — math 进阶、圆周率、分形、time/cmath、ticks 计时
- **Async and Concurrency** — asyncio, gather, select, coroutines, event synchronisation  
  **异步与并发** — asyncio、gather、select、协程、事件同步
- **Data and Serialization** — json, struct, re, hashlib, bisect, heapq  
  **数据与序列化** — json、struct、re、hashlib、bisect、heapq
- **Memory and Low-level** — uctypes, memoryview, gc, byte-order conversion  
  **内存与底层** — uctypes、memoryview、gc、字节序转换
- **Files and System** — io streams, vfs, os file and directory operations  
  **文件与系统** — io 流、vfs、os 文件与目录操作
- **List / Tuple** — CRUD, sorting, slice-copy pitfalls  
  **列表 / 元组** — 增删改查、排序、切片拷贝陷阱
- **framebuf** — framebuffer primitives, text, scrolling and blit  
  **framebuf** — 帧缓冲绘图原语、文本、滚动与 blit
- **array / sys / platform / binascii / collections / uctypes** — standard-module introduction  
  **array / sys / platform / binascii / collections / uctypes** — 标准模块上手
- **Algorithms** — classic sorting, searching and recursion  
  **算法** — 排序、查找、递归等经典算法

All examples are runnable MicroPython code — click **Run** to see the output.  
示例全部为可运行的 MicroPython 代码，直接点「运行」即可看到输出。

---

## Knowledge Base
## 知识库

The **Knowledge Base** tab is an offline quiz module; its question bank is separate from the page and can be replaced as a whole.  
「知识库」标签页是一个离线题库问答模块，题库与页面分离，同样可整体替换。

- Questions are compact arrays: `[category index, question, correct answer, [distractors…]]`; three distractors are taken with the answer and shuffled into A/B/C/D options.  
  题目为紧凑数组：`[分类索引, 题干, 正确答案, [干扰项…]]`；每题取 3 个干扰项，与答案一起打乱成 ABCD 四个选项。
- **Built-in bank**: `index.html` embeds 200 questions per language. It is used when `js/KnowledgeBase.js` is missing, fails to load or is empty; the header badge then shows "Built-in Bank" and the "data source" link and category filter are hidden.  
  **内置题库**：`index.html` 默认内嵌中英各 200 题。当 `js/KnowledgeBase.js` 缺失、载入失败或数据为空时自动启用，此时头部徽章显示「内置题库」，并隐藏「数据来自」链接与分类筛选。
- **Scoring**: +1 for a correct answer; the 💡 hint costs 5 points and removes one wrong option; the total score is persisted separately, and "Restart" clears only the current round's score and question count.  
  **计分**：答对 +1；「💡 提示」消耗 5 分并排除一个错误选项；累计总分单独持久化，「重新开始」只清本轮得分与答题数。
- **Interaction**: the next question follows automatically (1 s correct / 4 s wrong), with a "Next now" button to skip; the "Answered questions" card stays on the left (above in portrait mode), and details are appended with auto-scroll.  
  **交互**：答完自动进入下一题（对 1 秒 / 错 4 秒），可点「立即下一题」跳过；「已完成题目」卡片常驻左侧（竖屏在上方），作答明细逐条追加并自动滚到最新。
- **Language**: switching the UI language reloads the bank in that language (the built-in bank is bilingual); the current round is reset to avoid mixing languages.  
  **语言**：切换界面语言时题库会按语言重新载入（内置题库为中英双语），本轮进度重置以避免中英混排。

---

## Toolbox
## 工具箱

The **Toolbox** tab contains four tools — **Radix**, **Checksum**, **Time** and **Units** — all computed instantly and offline.  
「工具箱」标签页内置「进制」「校验」「时间」「单位」四个工具，即时计算、无需联网：

- **Radix**: enter a value in **Input data**; `0x` / `0b` / `0o` prefixes, underscores and arbitrary-size integers (BigInt) are supported. **Integers are converted as integers; values containing a decimal point are converted as floats** (the fractional part uses exact rational arithmetic, repeating decimals expand up to 40 digits, e.g. `0.1`(10) → `0.0001100110011…`(2)). Pick a base from **2–36** in the drop-down.  
  **进制转换**：在**输入数据**中输入待转换数据，支持 `0x`/`0b`/`0o` 前缀、下划线与任意大整数（BigInt）。**输入整数按整数转换，输入含小数点的浮点数按浮点转换**（分数部分用精确分数运算，循环小数最多展开 40 位，如 `0.1`(10)→`0.0001100110011…`(2)）。在**下拉框**选择 **2–36** 进制。
- **CRC**: supports widths **4–128**; 22 common presets (CRC-4/ITU, CRC-8/MAXIM, CRC-16/ARC, CRC-16/MODBUS, CRC-32, CRC-32C, CRC-64/ECMA-182, etc.) can fill the parameters, or you can set a custom polynomial (HEX), initial value and result XOR and toggle input/output reflection. Data can be **HEX mode** (two characters per byte) or **String mode** (UTF-8); results are shown in hex and decimal.  
  **校验**：支持位宽 **4–128** 的 CRC 校验，可从 22 种常用模式（CRC-4/ITU、CRC-8/MAXIM、CRC-16/ARC、CRC-16/MODBUS、CRC-32、CRC-32C、CRC-64/ECMA-182 等）一键填充参数，也可自定义多项式（HEX）、初始值、结果异或值，并切换输入/输出翻转。数据支持 **HEX 模式**（每两字符一字节）与 **字符串模式**（UTF-8 编码），结果同时输出十六进制与十进制。
  - **Checksums**: ten common checksums over the same data — 8/16-bit sum, XOR, LRC, NMEA-0183, Adler-32, Fletcher-8/16/32, BSD checksum.  
    **校验和**：对同一份待校验数据计算 10 种常用校验和——8/16 位累加和、异或（XOR）、纵向冗余校验（LRC）、NMEA-0183、Adler-32、Fletcher-8/16/32、BSD 校验和。
  - **File checksum**: select / drop **multiple files** at once and compute **CRC32 / MD5 / SHA-1 / SHA-256 / SHA-512** locally, shown in a table with name, size and digests; files are never uploaded — everything runs in the browser.  
    **文件校验**：支持一次选择 / 拖入**多个文件**，本地计算 **CRC32 / MD5 / SHA-1 / SHA-256 / SHA-512**，以表格展示文件名、大小与各摘要值；文件不上传，全部在浏览器内完成。
- **Time**: two independent time boxes; click the 📅 label before a box to open a calendar picker. Inputs accept Unix timestamps (seconds / milliseconds), ISO 8601 (with `Z` / `±HH:MM`), regular `YYYY-MM-DD` / `YYYY/MM/DD`, plain `HH:MM`, Chinese dates such as `2024年1月15日`, RFC 2822 / English dates, and relative values such as `now` / `today` / `tomorrow` / `yesterday`. Below the main input are a **multi-format conversion area** and **detailed time information**; entering two times computes the difference.  
  **时间**：两个独立时间框，点击标签前 📅 弹出日历时间选择器。输入框支持多种输入格式——Unix 时间戳（秒 / 毫秒）、ISO 8601（含 `Z` / `±HH:MM` 时区）、常规日期时间 `YYYY-MM-DD` / `YYYY/MM/DD`、纯时间 `HH:MM`、中文日期 `2024年1月15日`、RFC 2822 / 英文日期，以及 `now` / `今天` / `明天` / `昨天` 等相对时间。主输入框下方有**多格式互转区**，以及**详细时间信息**。输入两个时间自动计算时间差。
- **Units**: convert between many kinds of data; pick a category and choose suitable input/output units.  
  **单位**：多种类型的数据互转，可从类别中选择类型，在输入输出中选择合适的单位。

### Auto-copy Results on Click
### 点击结果自动复制

In the **Toolbox**, clicking a radix result, CRC result, checksum, file digest or time detail copies it to the clipboard. The **Auto-copy results on click** checkbox in the Options tab turns this off; it is **enabled by default**.  
「工具箱」中点击进制转换结果、CRC 结果、校验和、文件摘要或时间详情会复制到剪贴板。选项页中 **「点击结果自动复制」** 选框可关闭此行为，**默认开启**。

---

## Data Import / Export
## 数据导入 / 导出

**Export data** and **Import data** at the bottom of the Options tab back up / restore everything:  
选项页底部的「导出数据」与「导入数据」用于整体备份 / 恢复：

- **Export**: packages all `mp_` / `mp-` prefixed localStorage and Cookie parameters (theme, tab style, layout orientation, file pane width, REPL history and retention, open documents, game progress, knowledge-base total score, etc.) together with the whole file-system snapshot into a downloadable JSON file named `mpy_toolbox_` + date + `_` + time + `.json` (e.g. `mpy_toolbox_20260101_123045.json`).  
  **导出**：把所有 `mp_` / `mp-` 前缀的 localStorage 与 Cookie 参数（主题、标签样式、布局方向、文件列宽、REPL 历史及保留条数、打开的文档、各游戏进度、知识库总分等）连同整个文件系统快照打包为 JSON 文件下载，文件名为 `mpy_toolbox_` + 日期 + `_` + 时间 + `.json`（如 `mpy_toolbox_20260101_123045.json`）。
- **Import**: validates the backup, overwrites all current parameters and files, then reloads the page so the file system is remounted.  
  **导入**：校验备份格式后覆盖当前全部参数与文件系统文件，自动重新加载页面，使文件系统重新挂载生效。

---

## Context Menu
## 右键菜单

The browser's native context menu is suppressed page-wide; the menu depends on the component under the pointer:  
整个页面已屏蔽浏览器原生右键菜单，按所在组件显示对应菜单：

- **File list**: new folder, rename, delete, properties, download (see above).  
  **文件列表**：新建文件夹、改名、删除、属性、下载文件（见上文）。
- **Editor**: undo, redo, cut, copy, paste, select all.  
  **编辑框**：撤销、重做、剪切、复制、粘贴、全选。
- **Terminal output / REPL**: copy selection, copy all output, clear output, focus input.  
  **终端输出 / REPL**：复制选中、复制全部输出、清空输出、聚焦输入。
- **File tabs**: open, save, close, close others.  
  **文件标签**：打开、保存、关闭、关闭其他。
- **Other pages / components**: copy selection, switch theme, show/hide file list, change layout, reload the page.  
  **其他页面 / 组件**：复制选中文字、切换主题、显示 / 隐藏文件列表、切换布局、重新加载页面。

---

## Keyboard Shortcuts
## 快捷键

| Shortcut | Function |
|----------|----------|
| **快捷键** | **功能** |
| `Ctrl / ⌘ + Enter` | Run the current editor file<br>运行当前编辑文件 |
| `Ctrl / ⌘ + S` | Save the current file to the file system (unnamed files go to the current directory)<br>保存当前编辑文件到文件系统（未命名文件保存到当前目录 |
| `Ctrl / ⌘ + D` (REPL) | Soft-reset the kernel<br>软复位内核 |
| `Ctrl / ⌘ + /` | Toggle line comment<br>切换行注释 |
| `Ctrl / ⌘ + Z` | Undo<br>撤销 |
| `Ctrl / ⌘ + Shift + Z` / `Ctrl / ⌘ + Y` | Redo<br>重做 |
| `Ctrl / ⌘ + F` / `H` | Find / Find and replace<br>查找 / 查找并替换 |
| `Ctrl / ⌘ + G` | Jump to a line<br>跳转到指定行 |
| `Ctrl / ⌘ + L` | Select the current line<br>选中当前行 |
| `Ctrl / ⌘ + C` / `X` | Copy / cut the whole line when nothing is selected<br>未选中内容时复制 / 剪切整行 |
| `Ctrl / ⌘ + Shift + K` | Delete the current line<br>删除当前行 |
| `Alt + ↑ / ↓` | Move the current line up / down<br>上移 / 下移当前行 |
| `Shift + Alt + ↑ / ↓` | Duplicate the current line above / below<br>复制当前行到上方 / 下方 |
| `Home` | Jump to the first non-space character, then to column 0 on the next press<br>先跳到行首缩进处，再按一次跳到第 0 列 |
| `(` `[` `{` `"` `'` | Auto-close brackets / quotes; wrap the selection when there is one<br>自动补全配对的括号 / 引号，选中内容时直接包裹 |
| `Ctrl / ⌘ + = / -` | Zoom editor font (`0` resets; saved locally)<br>放大 / 缩小编辑器字号（`0` 复位，设置本地保存 |
| `Tab` | Complete / indent<br>补全 / 缩进 |
| `Ctrl / ⌘ + J` / `T` | Toggle light/dark theme<br>切换明暗主题 |
| `L` | Toggle vertical / horizontal split<br>切换上下 / 左右分区 |
| Double-click the splitter<br>双击分割条 | Reset the pane ratio<br>重置分区比例 |
| `Esc` | Close the info box<br>关闭信息框 |

---

## Updating
## 更新方式

Several update paths are available:  
系统提供几种更新方式：

**1. Check and update the kernel (recommended)**  
**1. 检查并更新内核（推荐）**

- Click the **Update** button in the toolbar; the page queries the npm registry (including mirrors) for the latest MicroPython kernel version.  
  点击工具栏「更新」按钮，程序会从 npm registry（含镜像）检测 MicroPython 内核最新版本。
- After confirmation, `wasm` and `mjs` are downloaded one by one — through `update.php` on HTTP, or directly by the browser in file mode.  
  确认后逐文件下载 `wasm` 与 `mjs`，HTTP 模式由 `update.php` 代理、file 模式由浏览器直接下载。
- Four CDNs are tried automatically: `jsdelivr`, `fastly`, `unpkg`, `jsdmirror`; manual download links are offered if automatic download is blocked.  
  支持 4 个 CDN 自动回退：`jsdelivr`、`fastly`、`unpkg`、`jsdmirror`；若自动下载被拦截，还提供手动下载链接。

**2. Upgrade the program itself**  
**2. 升级程序本体**

- The program version is centralised in `const APP_VERSION` in the config section (a single edit point) and shown in the info box.  
  程序版本号集中在配置区的 `const APP_VERSION`（单一修改点），显示于「关于」框正文。
- Download the latest main page from [GitHub](https://github.com/shaoziyang/MicroPythonPlayground) or [Gitee](https://gitee.com/shaoziyang/MicroPythonPlayground) and replace the old file.  
  请到 [GitHub](https://github.com/shaoziyang/MicroPythonPlayground) 或 [Gitee](https://gitee.com/shaoziyang/MicroPythonPlayground) 下载最新版主页面，替换旧文件即可。  

**3. Update the embedded kernel / examples / question bank (`build.py`)**  
**3. 更新内嵌内核 / 示例库 / 题库（build.py）**

The example and question-bank sources are Markdown files; convert them to `.js` with `data/convert.py`:  
题库与示例库的素材是 Markdown 格式文件，用 `data/convert.py` 把它转成 `.js` 格式：

```bash
cd data
python3 convert.py -e mpy_examples.md                        # -> mpy_examples.js
python3 convert.py -e mpy_examples_en.md -l en               # -> mpy_examples.en.js
python3 convert.py -k micropython_kb_200.md                  # -> KnowledgeBase.js
python3 convert.py -k micropython_kben_200.md -l en          # -> KnowledgeBase.en.js
```

- `-k` produces a knowledge base → `KnowledgeBase[.<lang>].js`; `-e` produces an example library → `mpy_examples[.<lang>].js`.  
  `-k` 知识库 → `KnowledgeBase[.<lang>].js`；`-e` 示例库 → `mpy_examples[.<lang>].js`。
- The `-l` language code is inserted before `.js` (`en` / `zh_cn`); only letters, digits, `_` and `-` are allowed.  
  `-l` 的语言代码插在 `.js` 之前（`en` / `zh_cn`），只允许字母、数字、`_`、`-`。
- Output goes to the **current directory**, never overwriting files in `data/` or `js/`; an existing same-name file is marked `[overwrote existing file]` in the summary.  
  输出到**当前目录**，不会覆盖 `data/` 或 `js/` 里的文件，同名文件已存在时摘要会标 `[overwrote existing file]`。
- Bad arguments (missing file, both `-k` and `-e`, invalid language code) print the full help.  
  参数有误（缺文件、同时使用 `-k` 与 `-e`、语言代码非法）会打印完整帮助。

**Markdown structure**  
**Markdown 结构**

Example library  
示例库

```markdown
# Lib Name
- version||1.0
- count||104
- date||2026-12-10 16:50:57

## category
- example name||example code
- example name||example code
```

Question bank  
知识库

```markdown
# Lib Name
- name||micropython
- url||https://docs.micropython.org/en/latest/
- version||2.0
- count||200
- date||2026-12-10 16:35:49

## category
- Question||answer||Interference Item 1||Interference Item 2||Interference Item 3||...
- Question||answer||Interference Item 1||Interference Item 2||Interference Item 3||...
```

Escaping: `\n`, `\r`, `\t`, `\\` in example code become real characters; Markdown escapes such as `\_` and `\[` in question text lose the backslash.  
转义约定：示例库代码里的 `\n` `\r` `\t` `\\` 还原成真实字符；题库文本里 `\_` `\[` 这类 Markdown 转义会去掉反斜杠。

`data/build.py` writes the kernel and data into `../index.html`, reading only from its own directory (`data/`):  
`data/build.py` 把内核与数据写进 `../index.html`，只读**脚本所在目录**（`data/`）里的文件：

| Purpose | Files read |
|---------|------------|
| 用途 | 读取的文件 |
| Kernel | `../js/micropython.mjs` + `../js/micropython.wasm` |
| 内核 | `../js/micropython.mjs` + `../js/micropython.wasm` |
| Examples | `data/mpy_examples.js`, `data/mpy_examples.en.js` |
| 示例库 | `data/mpy_examples.js`、`data/mpy_examples.en.js` |
| Question bank | `data/KnowledgeBase.js`, `data/KnowledgeBase.en.js` |
| 题库 | `data/KnowledgeBase.js`、`data/KnowledgeBase.en.js` |

```bash
python3 data/build.py          # or: cd data && python3 build.py
```

At startup it lists what is currently embedded in `index.html`:  
启动时先列出 `index.html` 中内置模块信息：

```
MicroPython ToolBox builder
  Copy the wasm kernel, the example library and the knowledge base into index.html,
  so the page runs as a single file.

  In index.html now:
    wasm      v1.29.0    693.2 KB  sha256 91e049bd built 2026-12-10 20:25
    examples  zh  15 categories / 104 examples   v1.0
              en  15 categories / 104 examples   v1.0
    knowledge zh  200 questions   v2.0   micropython 内置题库
              en  200 questions   v2.0   micropython

  0  Update all
  1  Update wasm              (js/micropython.mjs + js/micropython.wasm)
  2  Update examples          (data/mpy_examples.js, data/mpy_examples.en.js)
  3  Update knowledge base    (data/KnowledgeBase.js, data/KnowledgeBase.en.js)
Choice [0-3, q=quit]:
```

Enter a number to update, then return to the menu; `q` quits. You can also run `python3 data/build.py 0|1|2|3` directly (no menu).  
选数字即更新，完成回到菜单，`q` 退出；也可直接 `python3 data/build.py 0|1|2|3`（不显示菜单，直接执行）。

`data/build.py` and `data/convert.py` only use the Python standard library — no node / npm — with a built-in JS object-literal parser for the question bank files.  
`data/build.py` 和 `data/convert.py` 只依赖 Python 标准库，不需要 node / npm；内置一个 JS 对象字面量解析器读取题库文件。

> The config section sits at the end of the file and centralises `APP_VERSION`, the built-in example library, the built-in question bank, `USEFUL_LINKS` and first-run initialisation; edits take effect after a refresh.  
> 配置区位于文件末尾，集中了 `APP_VERSION`、内置示例库数据、内置知识库、`USEFUL_LINKS`（常用链接）与首次初始化，修改后刷新页面即生效，无需改动其它代码。

---

## Snake and Easter Eggs
## 贪吃蛇和彩蛋

The info box shows a **Snake** logo that can be controlled with the keyboard. There is also an egg 🥚 and several built-in surprises — 😉 go find them 🔍️.  
信息框显示一个 **贪吃蛇** Logo，它可以用键盘控制。此外还有一个彩蛋🥚，内置多个......，😉 等你去发现 🔍️。

💡 Answer more questions for a surprise.  
💡 多答题有惊喜。

---

## WorkBuddy Development History
## WorkBuddy 开发过程

The main features were iterated with **WorkBuddy** from scratch to `v2.20.236`. This section keeps only the **major** milestones;  
本项目主要功能由 **WorkBuddy** 持续迭代开发，从零演进到 `v2.20.236`。本节只保留**大功能**的演进脉络；

per-version, per-change details (implementation, fixes, pitfalls) live in [`change.log`](change.log), whose `[NN]` numbers match the milestones mentioned here.  
按版本、按改动的细节（实现方式、修复项、踩过的坑）全部记录在 [`change.log`](change.log)，其中的编号 `[NN]` 与本文提到的「里程碑 NN」一一对应。

| Stage<br>阶段 | Milestones<br>里程碑 | Major features<br>大功能 |
|-------|------------|----------------|
| **Single-page prototype**<br>**单页原型** | 1–8 | Info box, light/dark themes, offline icon inlining, kernel loading rework (inline → external bundle + classic Worker)<br>关于框 / 信息框、明暗主题、离线图标内联、内核加载方式重构（内联 → 外置 bundle + 经典 Worker） |
| **Multi-tab toolbox**<br>**多标签工具箱** | 9–13 | Five tabs (`mpy` / knowledge base / tools / options / about), large-screen games and unlock thresholds, Snake endless mode, multi-file IDE, system options<br>五个标签页（`mpy` / 知识库 / 计算 / 选项 / 关于）、小游戏大屏与解锁门槛、贪吃蛇无尽模式、多文件 IDE 化、系统选项 |
| **File system and tools**<br>**文件系统与计算** | 14–22 | `./lib` mapping → built-in `/flash` → whole wasm file system mounted at `/`; radix / CRC / time tools and the code assistant<br>`./lib` 映射 → 内置 `/flash` → 整个 wasm 文件系统挂到根目录 `/`；进制 / CRC / 时间工具与代码助手 |
| **More easter eggs**<br>**彩蛋扩张** | 23–56 | More games, saves, AI control, difficulty levels, hints, record panel, lists, mouse/touch gestures<br>增加数量、、存档、AI操作、难度、提示、记录面板、列表、鼠标触屏手势等 |
| **Multilingual and devices**<Br>**多语言与真机** | 59–71 | Chinese/English i18n, WebSerial connection to real boards (raw REPL kernel, on-board file read/write, faster connection and soft reset)<br>中英双语 i18n、WebSerial 直连开发板（raw REPL 内核、板载文件读写、连接与软复位提速） |
| **Editor and data**<br>**编辑器与数据** | 67–87 | Folding / outline / column selection / find-replace / VSCode shortcuts, backup format v2→v3 (XOR + checksum), external example and question libraries<br>折叠 / 大纲 / 列选 / 查找替换 / VSCode 快捷键、备份格式 v2→v3（异或 + 校验）、外部示例库与题库 |
| **Single-file delivery**<br>**单文件交付** | 87 | Kernel embedded in HTML (`script[type=text/plain]`) + `build.py`, code reorganised into modules `M0`–`M13`<br>内核内嵌进 HTML（`script[type=text/plain]`）+ `build.py` 构建工具，代码按 `M0`–`M13` 模块重排 |
| **Final polish**<br>**收尾打磨** | 88–92 | Info page rewritten as data-driven, directory split (`js/` runtime + `data/` sources), editor undo chain fixed, column selection reworked, `main.py` lifecycle<br>关于页数据驱动重写、目录分层（`js/` 运行时 + `data/` 源）、编辑器撤销链路修复、列选重做、`main.py` 生命周期 |
| **Text tools**<br>**文字工具** | 93 | added a Text tab to the toolbox (JSON beautify/validate/minify with syntax highlighting and error location, regex tester with group highlighting and templates, case & encoding conversion, batch text processing, UUID & random password)<br>工具箱新增「文字」子页（JSON 美化/校验/压缩与语法高亮和错误定位、正则测试与分组高亮和常用模板、大小写与编码转换、文本批处理、UUID 与随机密码） |
| **Text tools expanded**<br>**文字工具扩展** | 94 | JSON-to-type generation, batch operations, Cron expression parse/generate<br>JSON 转类型定义、文本批处理、Cron 表达式解析/生成 |

### Design Principles
### 设计取向

- **Single file first**: the kernel, examples and question bank can all be embedded in `index.html`; one double-click runs everything, and external files are only updatable copies with automatic fallback.  
  **单文件优先**：内核、示例库、题库都能内嵌进 `index.html`，一个文件双击即用；外置文件只是「可更新的副本」，缺失时自动回退。
- **Zero dependencies, zero build**: no front-end framework or bundler; `build.py` uses only the Python standard library; the editor is a native `textarea` plus a self-drawn highlight layer.  
  **零依赖零构建**：不引入前端框架与打包器，`build.py` 只用 Python 标准库；编辑器基于原生 `textarea` + 自绘高亮层。
- **Offline-ready**: icons, fonts and the kernel are all local; `file://` and disconnected use behave the same.  
  **离线可用**：图标、字体、内核全部本地化，`file://` 与断网环境功能一致。
- **Progressive enhancement**: WebAssembly, WebSerial and multi-CDN fallback all follow "use if available, degrade with a hint otherwise".  
  **渐进增强**：WebAssembly、WebSerial、多 CDN 回退都按「有则用、无则降级并提示」实现。

### Version Numbering

### 版本号规则

The format is `major.minor.build`.  
格式为 `主版本.次版本.build`。

| Part 段 | Name 名称 | Rule 递增规则 |
|------|------|------|
| 1st<br>第 1 位 | Major<br>主版本号 | Changed only when explicitly requested; never auto-incremented<br>仅在明确要求时变更，不自动递增 |
| 2nd<br>第 2 位 | Minor<br>次版本号 | +1 when this round adds a **major feature**, otherwise unchanged<br>本轮有**较大功能增加**时 +1，否则不变 |
| 3rd<br>第 3 位 | Build | **+1 on every change**; it does **not** reset when major/minor changes<br>**每次修改 +1**；主版本 / 次版本变化时**不归零** |

---

## Credits
## 鸣谢

- **MicroPython Chinese Community** — project design and maintenance  
  **MicroPython 中文社区** — 项目设计与维护
- **MicroPython** — the powerful embedded Python implementation  
  **MicroPython** — 强大的嵌入式 Python 实现
- **WorkBuddy** — development and iteration support  
  **WorkBuddy** — 开发与迭代支持

## Project Home
## 项目主页

- [![github](https://img.shields.io/badge/github-black?logo=github) GitHub](https://github.com/shaoziyang/MicroPythonPlayground)
- [![gitee](https://img.shields.io/badge/gitee-red?logo=gitee) Gitee](https://gitee.com/shaoziyang/MicroPythonPlayground)

## Online Demo
## 在线演示

Try it right in the browser — no installation needed:  
可直接在浏览器中体验，无需安装：

- https://shaoziyang.github.io/mpy_toolbox/
- https://mpytoolbox.netlify.app/
- https://mpy.kdns.fr/
- https://mpy.cu.ma/mpy/
- https://mpy.lxi.be/

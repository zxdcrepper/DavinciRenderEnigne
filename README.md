# Davici Render Engine

MicroPython 像素精灵渲染引擎

二维列表当图案画到屏幕上，支持调色板查色和整数倍放大
图案数据与颜色分离，换硬件时改数据，不改程序

引擎以开源协议发布，硬件适配持续扩充中

---

## 一、引擎里有什么

`DaviciRenderEngine.py` 提供以下内容，全部通过 `from DaviciRenderEngine import *` 引入：

```python
Char(s, x, y, c, TF=False)          # 函数，显示文字
Refresh(BackGroundColor)            # 函数，推屏 + 清屏

Normal.Pixel(PX, PY, W, H, SpriteList)                    # 类方法
Normal.Rect(PX, PY, W, H, SpriteList, RectLenth)          # 类方法

ColorPlate.Pixel(PX, PY, W, H, SpriteList, ColorList)             # 类方法
ColorPlate.Rect(PX, PY, W, H, SpriteList, RectLenth, ColorList)   # 类方法
```

`Normal` 和 `ColorPlate` 是类，`Pixel` 和 `Rect` 是它们的类方法，
不需要实例化，直接 `ColorPlate.Pixel(...)` 这样调。

两者的区别只有一个：

| 类 | 精灵里存什么 | 颜色从哪来 |
|---|---|---|
| `Normal` | 直接是颜色值 | 精灵自身 |
| `ColorPlate` | 调色板下标 | 传入的 `ColorList` |

---

## 二、精灵编辑器 PixelStudio

`pixelstudio.html`，双击用浏览器打开。无需安装，不联网，不上传任何数据。

画完点「导出列表」，复制到程序里就能用。

### 三种模式

| 编辑器模式 | 导出内容 | 用哪个方法画 |
|---|---|---|
| **ColorPlate** | `sprite`（下标）+ `colors`（色表） | `ColorPlate.Pixel` / `ColorPlate.Rect` |
| **Normal** | `sprite`（直接是 RGB565 色值） | `Normal.Pixel` / `Normal.Rect` |
| **单色** | `sprite`（`0` / `1` / `-1`） | `Normal.Pixel` / `Normal.Rect` |

### 其他功能

- **画笔 / 橡皮 / 填充**：快捷键 `B` / `E` / `F`
- **颜色**：`+颜色` 从取色器添加，点色块切换；`-1` 是透明
- **Rect 放大**：只影响画布格子大小预览，导出的是同一份数据，放大倍数在调用时传给 `RectLenth`
- **撤销 / 重做**：`Ctrl+Z` / `Ctrl+Shift+Z`（或 `Ctrl+Y`）
- **保存 JSON / 导入**：工程文件，可以接着改
- **自动存草稿**：刷新页面不丢，存在浏览器本地

导出时 ColorPlate 模式会**自动压缩调色板**——只保留精灵里实际用到的颜色，
并重排下标，`colors` 列表和 `sprite` 里的数字严格对应，不会有废色。

**注：此工具包有Deepseek开发，本人不负责其工作**

---

## 三、快速开始

### 第 1 步：安装引擎文件

把与你屏幕对应的那份 `DaviciRenderEngine.py`
拷贝到板子根目录（或 `/lib`）。文件名保持原样。

### 第 2 步：画精灵

浏览器打开 pixelstudio.html，画完导出，得到类似：

```python
sprite = [
    [-1, 0, -1],
    [ 0,  1,  0],
    [-1, 0, -1],
]

colors = [0x0000, 0xFFFF]
```

### 第 3 步：运行你的代码

```python
from DaviciRenderEngine import *

sprite = [
    [-1, 0, -1],
    [ 0,  1,  0],
    [-1, 0, -1],
]

colors = [0x0000, 0xFFFF]
BG = colors[0]

while True:
    ColorPlate.Pixel(10, 20, 3, 3, sprite, colors)
    Char("HI", 0, 0, colors[1])
    Refresh(BG)
```

---

## 四、精灵数据格式

就是一个二维列表，写在你自己的程序里：

```python
ship = [
    [-1, 0, -1],
    [ 0,  1,  0],
    [ 0, -1,  0],
]
```

一行一个子列表，一个元素一个像素：

| 元素 | 含义 |
|---|---|
| `-1` | 透明，不画，露出背景 |
| `0` | 用 `ColorList[0]` 画 |
| `1, 2, 3...` | 用 `ColorList[1]`、`ColorList[2]`… 画 |

两条硬要求：

1. 所有行长度必须一致，否则 `IndexError`
2. 元素值不能超出 `ColorList` 的下标范围（`-1` 除外）

尺寸自己数：

```python
W = len(ship[0])    # 宽（列数）
H = len(ship)       # 高（行数）
```

参数名叫 `SpriteLenth` / `SpriteHieght`，拼写照抄。
**宽高写反会画出转置的图案。**

---

## 五、调色板

`ColorList` 也是个列表，写在你自己的程序里：

```python
colors = [BG, ON]
#          [0] [1]
```

精灵里写 `1`，就取 `colors[1]`。写 `2` 就取 `colors[2]`，所以列表要够长：

```python
colors = [BG, ON, 0xF800, 0x07E0]
#          [0] [1]  [2]     [3]
```

同一份精灵配不同 `colors`，就是不同颜色，不用重画图案。

颜色值用 **RGB565**（16 位）。单色屏用 `0` / `1`。

***示例：***
| 颜色 | 值 | 颜色 | 值 |
|---|---|---|---|
| 黑 | `0x0000` | 白 | `0xFFFF` |
| 红 | `0xF800` | 绿 | `0x07E0` |
| 蓝 | `0x001F` | 黄 | `0xFFE0` |
| 青 | `0x07FF` | 洋红 | `0xF81F` |

> 编辑器导出的 `colors` 已经是 RGB565，直接粘贴即可。

---

## 六、绘制 API

### Char

```python
Char(s, x, y, c, TF=False)
```

| 参数 | 说明 |
|---|---|
| `s` | 字符串 |
| `x, y` | 左上角坐标 |
| `c` | 文字颜色（单色屏 `0`/`1`，彩色屏 RGB565） |
| `TF` | 反色标志，默认 `False`，一般不用 |

### Refresh

```python
Refresh(BackGroundColor)
```

先 `show()` 把缓冲推到屏幕，再用 `BackGroundColor` 清空缓冲。

### 精灵绘制

```python
Normal.Pixel(cls, PX, PY, SpriteLenth, SpriteHieght, SpriteList)
Normal.Rect(cls, PX, PY, SpriteLenth, SpriteHieght, SpriteList, RectLenth)
ColorPlate.Pixel(PX, PY, W, H, SpriteList, ColorList)
ColorPlate.Rect (PX, PY, W, H, SpriteList, RectLenth, ColorList)
```

| 参数 | 说明 |
|---|---|
| `PX, PY` | 精灵左上角在屏幕上的坐标，原点左上，x 向右 y 向下 |
| `W, H` | 精灵宽高，`len(list[0])` 和 `len(list)` |
| `SpriteList` | 精灵二维列表 |
| `RectLenth` | 放大倍数，只有 `Rect` 有 |
| `ColorList` | 调色板列表，只有 `ColorPlate` 有 |

- `Pixel`：1 个精灵像素 = 1 个屏幕像素
- `Rect`：1 个精灵像素 = `RectLenth × RectLenth` 的实心方块

> ⚠️ `ColorPlate.Rect` 的 `RectLenth` 夹在 `SpriteList` 和 `ColorList`
> **中间**，和 `ColorPlate.Pixel` 比就是中间多插一个，别放错位置。

放大 4 倍，占屏幕 12×12：

```python
ColorPlate.Rect(10, 20, 3, 3, ship, 4, colors)
```

---

## 七、渲染模型

`Refresh()` 干两件事：把缓冲推到屏幕，再把缓冲清成背景色。

对应写法：

```python
while True:
    ColorPlate.Pixel(x, 20, 3, 3, sprite, colors)
    Char("HI", 0, 0, colors[1])
    Refresh(BG)
    x = (x + 2) % 100
```

必须守住两条：

1. **一帧里只在最后调一次 `Refresh`**。中途调会让后半帧的内容丢掉。
2. **不调 `Refresh` 就什么都看不见。**

---

## 八、完整示例

同一帧画两个精灵，一个原尺寸、一个 4 倍放大：

```python
from DaviciRenderEngine import *

ball = [
    [-1, 0, -1],
    [ 0,  1,  0],
    [-1, 0, -1],
]

ship = [
    [ 1, -1, -1],
    [ 1,  1,  1],
    [-1, -1, -1],
]

colors = [0x0000, 0xFFFF, 0xF800]
BG = colors[0]
ON = colors[1]

x = 0
while True:
    ColorPlate.Pixel(x, 20, 3, 3, ball, colors)
    ColorPlate.Rect(80, 40, 3, 3, ship, 4, colors)
    Char("HI", 0, 0, ON)
    Refresh(BG)
    x = (x + 2) % 100
```

---

## 九、移植
注意：如果您在修改时使用了该硬件的特殊功能，则此代码可能不支持移植，除非拥有与其相同功能的函数

换硬件时改三处：

**1. 换引擎文件**

把板子上的 `DaviciRenderEngine.py` 换成版本下对应硬件的那份。
文件名不变，程序里的 `from DaviciRenderEngine import *` 不用动。

**2. 改程序里的颜色常量**

```python
# 单色屏
BG, ON = 0, 1
colors = [BG, ON]

# 彩色屏
BG, ON = 0x0000, 0xFFFF
colors = [BG, ON, 0xF800]
```

**3. 移植特殊功能**

如果您的代码使用了原硬件的特殊功能，则需要在目标硬件中寻找平替
如没有，则需要手动复现或者移除调用了这个函数的功能

其他东西都不动：精灵列表、坐标、宽高、放大倍数、主循环。

**验收三步**

- [ ] 颜色对不对（`1` 在这个屏上是亮还是黑）
- [ ] 形状对不对（没转置 = 宽高没传反）
- [ ] 位置对不对（原点在左上，方向没镜像）

> 前提：精灵得用 `ColorPlate` + 下标。
> 用了 `Normal` 写死色值，就需要重新绘画

---

## 十、适配更多硬件

引擎只依赖 5 个底层方法：

```python
xxx.pixel(x, y, c)                 # 画点
xxx.fill_rect(x, y, w, h, c)       # 画实心矩形
xxx.fill(c)                        # 整屏填充
xxx.show()                         # 推缓冲上屏
xxx.DispChar(s, x, y, c, invert)   # 显示文字
```

适配一个新硬件需要把这 5 个调用指向该硬件的驱动对象，
`Char` / `Refresh` / `Normal` / `ColorPlate` 的名字和参数顺序保持原样。
这样上层的精灵解析、查色、放大逻辑一行不用改。
并且可以根据目标硬件推出其特殊功能，并命名类为`Special`

---

## 十一、常见问题

| 现象 | 原因 | 解决 |
|---|---|---|
| 全黑，什么都没有 | 没调 `Refresh` | 每帧末尾加 `Refresh(BG)` |
| 只画出一部分 | 中途调了 `Refresh` | 一帧只调一次 |
| 图案转置 / 形状不对 | 宽高传反 | `W=len(list[0])`，`H=len(list)` |
| `IndexError` | 精灵某行长度不一致 | 补齐到相同长度 |
| 取色时 `IndexError` | 精灵里的下标超出 `colors` | 加长 `colors` 或改小下标 |
| `TypeError: missing argument` | `ColorPlate` 漏传 `ColorList` | 补上最后一个参数 |
| 该亮的不亮 / 颜色发暗 | 颜色值不是 RGB565 | 用 `0xF800` 这类 16 位值 |
| 精灵周围有黑框 | 用了 `0` 没用 `-1` | `-1` 才是透明 |
| 画出屏幕外 | 坐标 + 尺寸超范围 | 检查 `PX + W×RectLenth`、`PY + H×RectLenth` |
| 闪烁 / 卡顿 | 精灵太大或同屏太多 | 缩小数据用 `Rect` 放大，或减精灵数量 |
|AttributeError: 'Special' object has no attribute 'XXX'|没有此特殊功能|寻找平替或者放弃功能|

---

## 十二、开源协议

LGPL v2.1 License，详见仓库根目录 `LICENSE`。

欢迎提交新硬件的修改版，按第十节的接口约定即可。
分发衍生版本时保留原始版权声明与协议文本。

欢迎提交新硬件的适配文件，按第十节的接口约定即可。

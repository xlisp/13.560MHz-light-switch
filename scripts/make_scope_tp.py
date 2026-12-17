from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DOCS.mkdir(parents=True, exist_ok=True)

FONT_BOLD = "/System/Library/Fonts/STHeiti Medium.ttc"
FONT_REG = "/System/Library/Fonts/Hiragino Sans GB.ttc"

def font(size, bold=False):
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)

tx = Image.open(ROOT / "13.560MHz-遥控开关-发射端.png").convert("RGB")
rx = Image.open(ROOT / "马达-接受端.png").convert("RGB")

target_h = 1040
tx_scale = target_h / tx.height
tx_w = int(tx.width * tx_scale)
tx = tx.resize((tx_w, target_h), Image.Resampling.LANCZOS)
rx_w, rx_h = rx.size

ML = 440
TX_R = 450
GAP = 60
RX_L = 460
MR = 480
TOP, BOT = 160, 125

tx_x0, tx_y0 = ML, TOP
rx_x0, rx_y0 = ML + tx_w + TX_R + GAP + RX_L, TOP
W = rx_x0 + rx_w + MR
H = TOP + target_h + BOT

canvas = Image.new("RGB", (W, H), (14, 19, 27))
draw = ImageDraw.Draw(canvas)

# Header Banner
draw.rectangle([(0, 0), (W, 118)], fill=(22, 31, 45))
draw.line([(0, 118), (W, 118)], fill=(34, 211, 238), width=3)
draw.text((48, 18), "200MHz 示波器（如 Tektronix TBS2202B）实测方波 / 波形测试点标注图", font=font(36, True), fill=(248, 250, 252))
draw.text((48, 70), "提示：433.92MHz 射频载波超出 200MHz 带宽无法直测，但所有基带数字方波（1Hz~5kHz）和 13.5MHz 晶振正弦波均可清晰捕获！（探头务必拨到 10X 档）", font=font(20), fill=(125, 211, 252))

div_x = ML + tx_w + TX_R + GAP // 2
draw.line([(div_x, TOP - 20), (div_x, H - 90)], fill=(51, 65, 85), width=2)

draw.text((tx_x0, TOP - 30), "【发射端】注意：金属电池壳为正极(+)，地夹切勿夹外壳！", font=font(21, True), fill=(250, 204, 21))
draw.text((rx_x0, TOP - 30), "【接收端】★ 强烈建议优先测此板，全部都是标准 0~3.7V 数字方波！", font=font(21, True), fill=(74, 222, 128))

canvas.paste(tx, (tx_x0, tx_y0))
draw.rectangle([(tx_x0-2, tx_y0-2), (tx_x0+tx_w+2, tx_y0+target_h+2)], outline=(71, 85, 105), width=2)

canvas.paste(rx, (rx_x0, rx_y0))
draw.rectangle([(rx_x0-2, rx_y0-2), (rx_x0+rx_w+2, rx_y0+rx_h+2)], outline=(71, 85, 105), width=2)

def txp(x, y):
    return (int(tx_x0 + x * tx_scale), int(tx_y0 + y * tx_scale))

def rxp(x, y):
    return (rx_x0 + x, rx_y0 + y)

def tp_dot(pt, tag, color):
    x, y = pt
    draw.ellipse([(x-14, y-14), (x+14, y+14)], fill=color, outline=(255, 255, 255), width=3)
    draw.text((x - (7 if len(tag)==1 else 12), y - 9), tag, font=font(16, True), fill=(15, 23, 42))

def callout(anchor, box_xy, title, line1, line2, color, side="left", bw=415, badge=None):
    ax, ay = anchor
    bx, by = box_xy
    bh = 104 if line2 else 76
    if side == "left":
        rx0, ry0, rx1, ry1 = bx - bw, by - bh//2, bx, by + bh//2
        elbow = (bx + 22, by)
    else:
        rx0, ry0, rx1, ry1 = bx, by - bh//2, bx + bw, by + bh//2
        elbow = (bx - 22, by)

    draw.line([(ax, ay), elbow, (bx, by)], fill=color, width=3)
    if badge:
        tp_dot((ax, ay), badge, color)
    else:
        draw.ellipse([(ax-7, ay-7), (ax+7, ay+7)], fill=color, outline=(255,255,255), width=2)

    draw.rounded_rectangle([(rx0, ry0), (rx1, ry1)], radius=9, fill=(24, 34, 49), outline=color, width=2)
    draw.text((rx0 + 14, ry0 + 10), title, font=font(19, True), fill=color)
    draw.text((rx0 + 14, ry0 + 40), line1, font=font(15), fill=(241, 245, 249))
    if line2:
        draw.text((rx0 + 14, ry0 + 66), line2, font=font(14.5), fill=(148, 163, 184))

# ===== TX TEST POINTS =====
# TX GND warning
callout(
    txp(335, 380), (tx_x0 - 28, TOP + 340),
    "GND_T：发射端地线参考点",
    "接纽扣电池底部负极焊盘 / 中间大铜皮",
    "注意：金属弹片外壳是正极(+3V)，绝对不能夹外壳！",
    (148, 163, 184), "left", 400, "G"
)
# SW0 trigger
callout(
    txp(358, 190), (tx_x0 - 28, TOP + 165),
    "SW0：发射按键触发测试",
    "按住 SW0 期间发射端才上电工作",
    "平时整板休眠 0V，不按按键测不到任何波形",
    (250, 204, 21), "left", 400, "S"
)

# TX Right
callout(
    txp(638, 178), (tx_x0 + tx_w + 28, TOP + 155),
    "T1：Y1 晶振脚（13.560MHz 正弦波）",
    "按 SW0 出现 13.560MHz 清晰正弦波",
    "设置：10X 探头 | 500mV/div | 50ns/div",
    (192, 132, 252), "right", 405, "T1"
)
callout(
    txp(538, 260), (tx_x0 + tx_w + 28, TOP + 315),
    "T2：L1 左端（ASK 调制包络轮廓）",
    "433M 载波被 200M 带宽衰减，但可见包络方波",
    "设置：10X | 200~500mV/div | 2ms/div（不如测接收端TP1）",
    (96, 165, 250), "right", 405, "T2"
)
callout(
    txp(592, 712), (tx_x0 + tx_w + 28, TOP + 760),
    "T3：发射 LED / R1 端（状态方波）",
    "按 SW0 时跳变 0V <-> 3V（部分芯片带脉冲闪烁）",
    "设置：10X | 1V/div | 10ms/div | 上升沿触发",
    (74, 222, 128), "right", 405, "T3"
)

# ===== RX TEST POINTS =====
# RX Left
callout(
    rxp(418, 148), (rx_x0 - 28, TOP + 125),
    "★ TP1：012 接收芯片第 5/6 脚（编码方波）",
    "0~3.7V 标准 ASK 解调方波！按遥控瞬间变规整码流",
    "设置：10X | 2V/div | 2ms/div(细看500us) | Single 1.8V",
    (56, 189, 248), "left", 420, "1"
)
callout(
    rxp(285, 362), (rx_x0 - 28, TOP + 310),
    "★ TP2：PT2041AT 第 1 脚 QC（触摸方波）",
    "方案 B 必测！碰弹簧输出 0V <-> 3.7V 干净方波阶跃",
    "设置：10X | 2V/div | 200ms/div | 确认高/低有效电平",
    (244, 63, 94), "left", 420, "2"
)
callout(
    rxp(225, 362), (rx_x0 - 28, TOP + 500),
    "GND：示波器黑夹子最佳接地点",
    "ER1 最下方大焊盘 S（或 PT2041AT 下排中间 2 脚）",
    "焊盘大、离高压/芯片脚远，夹这里最稳不易短路！",
    (148, 163, 184), "left", 420, "G"
)

# RX Right
callout(
    rxp(560, 105), (rx_x0 + rx_w + 28, TOP + 115),
    "TP5：13.52127 晶振脚（本振正弦波）",
    "通电即连续输出 13.52127MHz 正弦波（200M轻松看）",
    "设置：10X（防停振！）| 500mV/div AC | 50ns/div",
    (192, 132, 252), "right", 435, "5"
)
callout(
    rxp(645, 225), (rx_x0 + rx_w + 28, TOP + 275),
    "TP4：马达滤波电容端（OUT1/OUT2 方波）",
    "动作时输出 0~3.7V 驱动方波（带电机换向毛刺）",
    "设置：10X | 2V/div | 200ms/div",
    (251, 191, 36), "right", 435, "4"
)
callout(
    rxp(610, 315), (rx_x0 + rx_w + 28, TOP + 435),
    "★ TP3：FM116C 左侧 2/3 脚（IN1/IN2 方波）",
    "CH1接IN1 + CH2接IN2：清晰看到正转→停顿→反转方波",
    "设置：双通道 2V/div | 200ms/div | CH1 上升沿 Single",
    (74, 222, 128), "right", 435, "3"
)
callout(
    rxp(622, 372), (rx_x0 + rx_w + 28, TOP + 605),
    "TP6：工作蓝灯 / 202 电阻端（状态方波）",
    "每次收到遥控或触摸触发时输出闪烁/脉冲方波",
    "设置：10X | 2V/div | 100ms/div",
    (34, 211, 238), "right", 435, "6"
)

# Bottom quick-setup bar for TBS2202B
draw.rectangle([(48, H - 96), (W - 48, H - 18)], fill=(22, 31, 45), outline=(56, 189, 248), width=2)
draw.text((70, H - 84), "Tektronix TBS2202B 实测三步速查：① 探头实体开关 + 示波器通道菜单都设为【10X】，耦合选【DC】；② 接地夹稳夹接收板【G】点（ER1 下焊盘 S）；", font=font(18, True), fill=(248, 250, 252))
draw.text((70, H - 52), "③ 先点【TP1】看 433M 解调编码方波（2ms/div），再点【TP2】验证方案 B 触摸电平，最后用双通道点【TP3】看马达正反转完整时序（200ms/div）！", font=font(18), fill=(134, 239, 172))

out_path = DOCS / "04_示波器测试点标注图.png"
canvas.save(out_path)
print("Saved:", out_path, canvas.size)

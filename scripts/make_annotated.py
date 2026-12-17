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

ML = 420
TX_R = 440
GAP = 60
RX_L = 440
MR = 460
TOP, BOT = 155, 90

tx_x0, tx_y0 = ML, TOP
rx_x0, rx_y0 = ML + tx_w + TX_R + GAP + RX_L, TOP
W = rx_x0 + rx_w + MR
H = TOP + target_h + BOT

canvas = Image.new("RGB", (W, H), (15, 20, 28))
draw = ImageDraw.Draw(canvas)

# Header Banner
draw.rectangle([(0, 0), (W, 115)], fill=(23, 31, 43))
draw.line([(0, 115), (W, 115)], fill=(56, 189, 248), width=3)
draw.text((48, 20), "433.92MHz 无线遥控开关 — 实拍主板元件与【方案 B】改装切入点标注图", font=font(36, True), fill=(248, 250, 252))
draw.text((48, 70), "发射频点：13.560MHz × 32 = 433.92MHz   |   接收本振：13.52127MHz × 32 = 432.68MHz (超外差中频 IF ≈ 1.24MHz)   |   红色高亮 = 方案 B 改造位置", font=font(20), fill=(148, 163, 184))

# Center divider
div_x = ML + tx_w + TX_R + GAP // 2
draw.line([(div_x, TOP - 20), (div_x, H - 40)], fill=(51, 65, 85), width=2)

# Board titles
draw.text((tx_x0, TOP - 30), "【图1：发射端】PCB: DCYK-V1（方案 B 改完后可弃用）", font=font(22, True), fill=(74, 222, 128))
draw.text((rx_x0, TOP - 30), "【图2：接收端 / 马达板】PCB: HPDZ HWSP-V1（方案 B 改装主板）", font=font(22, True), fill=(56, 189, 248))

canvas.paste(tx, (tx_x0, tx_y0))
draw.rectangle([(tx_x0-2, tx_y0-2), (tx_x0+tx_w+2, tx_y0+target_h+2)], outline=(71, 85, 105), width=2)

canvas.paste(rx, (rx_x0, rx_y0))
draw.rectangle([(rx_x0-2, rx_y0-2), (rx_x0+rx_w+2, rx_y0+rx_h+2)], outline=(71, 85, 105), width=2)

def txp(x, y):
    return (int(tx_x0 + x * tx_scale), int(tx_y0 + y * tx_scale))

def rxp(x, y):
    return (rx_x0 + x, rx_y0 + y)

def draw_box(p0, p1, color, width=3):
    draw.rectangle([p0, p1], outline=color, width=width)

def callout(anchor, box_xy, title, subtitle, color=(56, 189, 248), side="left", bw=385, highlight=False):
    ax, ay = anchor
    bx, by = box_xy
    bh = 74 if subtitle else 44
    if side == "left":
        rx0, ry0, rx1, ry1 = bx - bw, by - bh//2, bx, by + bh//2
        elbow = (bx + 22, by)
    else:
        rx0, ry0, rx1, ry1 = bx, by - bh//2, bx + bw, by + bh//2
        elbow = (bx - 22, by)

    draw.line([(ax, ay), elbow, (bx, by)], fill=color, width=3)
    r = 6
    draw.ellipse([(ax-r, ay-r), (ax+r, ay+r)], fill=color, outline=(255,255,255), width=2)

    bg = (78, 18, 28) if highlight else (27, 37, 53)
    draw.rounded_rectangle([(rx0, ry0), (rx1, ry1)], radius=8, fill=bg, outline=color, width=3 if highlight else 2)
    draw.text((rx0 + 14, ry0 + 10), title, font=font(20, True), fill=(255, 238, 238) if highlight else (248, 250, 252))
    if subtitle:
        draw.text((rx0 + 14, ry0 + 40), subtitle, font=font(15), fill=(254, 202, 202) if highlight else (186, 202, 220))

# ===== TX ANNOTATIONS =====
draw_box(txp(275, 130), txp(450, 250), (250, 204, 21), 3)
draw_box(txp(470, 145), txp(605, 245), (56, 189, 248), 3)
draw_box(txp(608, 152), txp(668, 238), (192, 132, 252), 3)
draw_box(txp(505, 246), txp(668, 300), (96, 165, 250), 2)

# TX Left
callout(txp(315, 190), (tx_x0 - 28, TOP + 165), "SW0 红色轻触按键", "按下触发 433M 发射（对角脚为开关两端）", (250, 204, 21), "left", 370)
callout(txp(145, 450), (tx_x0 - 28, TOP + 485), "PCB 蛇形发射天线", "433.92MHz 印制板载天线", (74, 222, 128), "left", 370)
callout(txp(335, 670), (tx_x0 - 28, TOP + 740), "CR2032 3V 纽扣电池座", "金属弹片=电池正极(+)  底部焊盘=负极(-)", (148, 163, 184), "left", 370)

# TX Right
callout(txp(550, 175), (tx_x0 + tx_w + 30, TOP + 120), "433M 编码+发射二合一 IC", "内置 32 倍频 PLL + 固定码编码器", (56, 189, 248), "right", 390)
callout(txp(640, 195), (tx_x0 + tx_w + 30, TOP + 235), "Y1: 13.560MHz 无源晶振", "32 倍频后发射 433.92MHz 载波", (192, 132, 252), "right", 390)
callout(txp(590, 275), (tx_x0 + tx_w + 30, TOP + 350), "L1 / L2(24nH) / C4(7pF)", "射频输出 π 型 LC 阻抗匹配网络", (96, 165, 250), "right", 390)
callout(txp(488, 278), (tx_x0 + tx_w + 30, TOP + 465), "R1 (202 = 2kΩ)", "发射状态指示灯限流电阻", (148, 163, 184), "right", 390)
callout(txp(592, 712), (tx_x0 + tx_w + 30, TOP + 775), "发射状态 LED", "按键按下发射时点亮", (74, 222, 128), "right", 390)

# ===== RX ANNOTATIONS =====
draw_box(rxp(285, 60), rxp(425, 180), (56, 189, 248), 3)
draw_box(rxp(460, 52), rxp(660, 155), (192, 132, 252), 3)
draw_box(rxp(268, 285), rxp(352, 378), (244, 63, 94), 4)       # PT2041AT highlight!
draw_box(rxp(372, 235), rxp(498, 632), (251, 146, 60), 3)      # Touch spring highlight!
draw_box(rxp(475, 215), rxp(595, 372), (34, 211, 238), 3)      # MCU
draw_box(rxp(598, 262), rxp(676, 348), (74, 222, 128), 3)      # FM116C
draw_box(rxp(415, 822), rxp(495, 902), (250, 204, 21), 3)      # 57CL
draw_box(rxp(525, 882), rxp(605, 955), (251, 191, 36), 3)      # R302b

# Pin 1 marker on PT2041AT
p1x, p1y = rxp(285, 362)
draw.ellipse([(p1x-7, p1y-7), (p1x+7, p1y+7)], fill=(244, 63, 94), outline=(255,255,255), width=2)

# RX Left
callout(rxp(170, 100), (rx_x0 - 30, TOP + 85), "433M 天线匹配网络 + 012 接收 IC", "超外差 ASK 解调，解调数据送主控 MCU", (56, 189, 248), "left", 395)
callout(rxp(150, 315), (rx_x0 - 30, TOP + 205), "ER1 预留红外接收焊盘（空焊）", "V=VCC / D=DATA / S=GND（可作取电参考点）", (148, 163, 184), "left", 395)
callout((p1x, p1y), (rx_x0 - 30, TOP + 345), "★ 方案 B 核心：PT2041AT 触摸 IC", "左下角 1 脚(QC)=触发输出，方案 B 注入点！", (244, 63, 94), "left", 395, highlight=True)
callout(rxp(145, 580), (rx_x0 - 30, TOP + 565), "PCB 蛇形接收天线（白油下）", "433.92MHz 接收天线（方案 B 无需改动）", (96, 165, 250), "left", 395)
callout(rxp(385, 935), (rx_x0 - 30, TOP + 865), "充电红灯 / 充满蓝灯 + USB 焊盘", "底部 4 孔为背面 USB 充电口固定脚", (250, 204, 21), "left", 395)

# RX Right
callout(rxp(560, 105), (rx_x0 + rx_w + 30, TOP + 100), "13.52127MHz 超外差本振晶振", "32 倍频 432.68MHz，与 433.92MHz 混频", (192, 132, 252), "right", 410)
callout(rxp(645, 225), (rx_x0 + rx_w + 30, TOP + 215), "马达滤波电容（过孔连背面马达）", "消除直流电机换向火花干扰", (74, 222, 128), "right", 410)
callout(rxp(638, 305), (rx_x0 + rx_w + 30, TOP + 330), "FM116C 单通道 H 桥电机驱动", "2.5~5V / 600mA，控制马达正转按压+反转回位", (74, 222, 128), "right", 410)
callout(rxp(550, 345), (rx_x0 + rx_w + 30, TOP + 445), "无丝印 SOP-8 主控 MCU + 工作蓝灯", "接收触摸/遥控脉冲后自动执行整套按压时序", (34, 211, 238), "right", 410)
callout(rxp(438, 558), (rx_x0 + rx_w + 30, TOP + 575), "★ 方案 B：拆除触摸弹簧", "原为手动触摸电极，拆除防止误触发", (251, 146, 60), "right", 410, highlight=True)
callout(rxp(455, 862), (rx_x0 + rx_w + 30, TOP + 820), "57CL 单节锂电充电管理 IC", "4.2V 线性充电（类似 TP4057），驱动红蓝灯", (250, 204, 21), "right", 410)
callout(rxp(565, 920), (rx_x0 + rx_w + 30, TOP + 935), "R302b 锂电二合一保护 IC + 101(100Ω)", "过充/过放/过流/短路保护，保护后输出系统供电", (251, 191, 36), "right", 410)

# Footer note
draw.text((48, H - 52), "注：PT2041AT 管脚顺序（正放丝印）：下排左→右为 1(QC输出)、2(VSS地)、3(TCH接202电阻与弹簧)；上排右→左为 4(AHLB)、5(VDD电源)、6(TOG)。", font=font(18), fill=(203, 213, 225))

out_path = DOCS / "01_主板元件标注图.png"
canvas.save(out_path)
print("Saved:", out_path, canvas.size)

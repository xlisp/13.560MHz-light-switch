# 433.92MHz 遥控开关解析与【方案 B】1 分钟自动按键器改装指南

## 一、图纸目录

1. **主板元件实拍标注图**：[01_主板元件标注图.png](file:///Users/xlisp/PyPro/13.560MHz-light-switch/docs/01_主板元件标注图.png)
2. **完整系统电路原理图**：[02_完整系统电路原理图.png](file:///Users/xlisp/PyPro/13.560MHz-light-switch/docs/02_完整系统电路原理图.png)（矢量原图：[02_完整系统电路原理图.svg](file:///Users/xlisp/PyPro/13.560MHz-light-switch/docs/02_完整系统电路原理图.svg)）
3. **方案 B 一体化改装接线图**：[03_方案B改装接线图.png](file:///Users/xlisp/PyPro/13.560MHz-light-switch/docs/03_方案B改装接线图.png)（矢量原图：[03_方案B改装接线图.svg](file:///Users/xlisp/PyPro/13.560MHz-light-switch/docs/03_方案B改装接线图.svg)）
4. **配套固件代码**：
   - ATtiny85 超低功耗版：[attiny85_auto_clicker.ino](file:///Users/xlisp/PyPro/13.560MHz-light-switch/firmware/attiny85_auto_clicker/attiny85_auto_clicker.ino)
   - ESP32-C3 SuperMini 免烧录器 USB 直刷版：[esp32c3_auto_clicker.ino](file:///Users/xlisp/PyPro/13.560MHz-light-switch/firmware/esp32c3_auto_clicker/esp32c3_auto_clicker.ino)

---

## 二、方案 B 施工步骤（一步一步照做）

### 第 1 步：上电测量原板触摸输出极性与动作模式（动烙铁前必做！）
1. 保持接收板通电（电池有电或插着 USB）。
2. 万用表拨到 **直流电压 20V 档**：
   - 黑表笔接 `PT2041AT` 下排中间 **2 脚（VSS 地）**；
   - 红表笔接 `PT2041AT` 下排最左 **1 脚（QC 输出，旁边有丝印小圆点）**。
3. 记下两个现象：
   - **电压变化**：
     - 未碰弹簧 `0V`，手碰弹簧瞬间跳到 `~3.7V` → **高电平有效（`TRIGGER_ACTIVE_HIGH = true`）**；
     - 未碰弹簧 `~3.7V`，手碰弹簧瞬间降到 `0V` → **低电平有效（`TRIGGER_ACTIVE_HIGH = false`）**。
   - **马达动作**：
     - 碰一次弹簧，机械臂压下后**自动缩回** → **模式 1（单脉冲）**；
     - 碰一次弹簧，机械臂压下后**停在底部不动**，再碰一次才抬起 → **模式 2（双脉冲）**。

---

### 第 2 步：拆焊 2 个原件（给定时模块腾出注入点）
1. **拆触摸弹簧**：烙铁融化中间螺旋弹簧底部的焊锡，拔下弹簧（避免装壳后误触）。
2. **拆 `PT2041AT`**：用风枪或刀头烙铁堆锡取下 SOT23-6 芯片 `PT2041AT`（若无风枪，也可用尖头烙铁+镊子仅将左下角 **第 1 脚** 挑起悬空，但整颗拆掉最干净且省去 2µA 功耗）。
3. 清理焊盘，确认以下 3 个关键焊盘完好且互不连锡（以主板正放、原 `PT2041AT` 丝印正立为视角）：
   - **第 1 脚（下排最左）**：`TRIG` 触发信号注入点（直通主控 MCU `TOUCH_IN`）
   - **第 2 脚（下排中间）**：`GND_SYS` 系统公共地
   - **第 5 脚（上排中间）**：`VBAT_SYS` 锂电池经保护后的系统电源正（3.0~4.2V）

---

### 第 3 步：选择并焊接定时核（B-1 / B-2 二选一）

#### 选项 B-1：微型单片机（强烈推荐，精准且兼容单/双脉冲）
- **如果你手头没烧录器**：选 **ESP32-C3 SuperMini**（约 10 元），Type-C 插电脑用 Arduino IDE 直接烧录 `esp32c3_auto_clicker.ino`，按第 1 步实测结果修改 `#define TRIGGER_ACTIVE_HIGH`。
  - *ESP32-C3 供电提示*：最稳的方式是接收板长期插着 USB 供电，直接从接收板 USB 接口的 **5V** 焊盘引一根红线到 ESP32-C3 的 `5V` 脚，两板 `GND` 共地，`IO4` 串 `1kΩ` 电阻接 `PT2041AT` 第 1 脚焊盘。
- **如果你想用电池供电、极限小体积**：选 **ATtiny85**（DIP-8 或 SOP-8），烧录 `attiny85_auto_clicker.ino`，直接接 `PT2041AT` 的 5 脚（VCC）和 2 脚（GND），`PB0` 串 `1kΩ` 接 1 脚焊盘。

#### 选项 B-2：纯硬件免编程（CMOS 低压版 `TLC555` / `ICM7555`）
- **切忌使用老式 NE555**（NE555 最低工作电压 4.5V，锂电池 3.7V 无法稳定起振），必须买 **TLC555 / ICM7555 / LMC555**。
- 仅适用于**模式 1（自动回弹型机械臂）**。
- 按 [03_方案B改装接线图.png](file:///Users/xlisp/PyPro/13.560MHz-light-switch/docs/03_方案B改装接线图.png) 右半区焊接：
  - 若实测高电平有效：`R1 = 4.7kΩ`，`R2 = 820kΩ`，`C1 = 100µF/10V`，`D1 = 1N5819` → 输出 0.33s 高电平脉冲 / 57s 低电平等待。
  - 若实测低电平有效：直接把 `R1` 和 `R2` 阻值对调（`R1 = 820kΩ`，`R2 = 4.7kΩ`）即可。

---

### 第 4 步：联调与长期运行建议
1. **先做通电测试**：把代码里的 `INTERVAL_SECONDS`（或 `INTERVAL_MS`）先临时改成 **5 秒**，上电观察马达是否每 5 秒干净利落地按压并回位一次、蓝灯同步闪烁。确认无误后再改回 **60 秒**（或者配合 `RANDOM_JITTER_MS = 5000` 做成 55~65 秒随机间隔）。
2. **机械固定**：把外壳装回，用 3M 纳米双面胶固定在键盘角落（推荐压 **Shift / Ctrl / F15 / ScrollLock** 等不会误输入字符的键，或外接鼠标的侧键/微动上）。
3. **长期供电**：每分钟动作 1 次一天要动 1440 次，原装小软包锂电池大概撑 1~2 天；建议平时直接插一根 USB-5V 线供电，原板 `57CL` 充电芯片会自动浮充维护电池。

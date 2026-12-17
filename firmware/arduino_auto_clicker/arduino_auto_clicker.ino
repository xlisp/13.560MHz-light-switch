/*
 * 433M 遥控开关 -> 方案 B 一体化“每 1 分钟自动按键器”通用调试版固件
 * 适用开发板：Arduino Nano / Uno / Pro Mini (3.3V 或 5V 均可)
 *
 * 硬件接线（对接原板 PT2041AT 拆焊后的焊盘）：
 *   Arduino GND -> 原板 PT2041AT 第 2 脚焊盘 (GND_SYS)
 *   Arduino D3  -> 串联 1kΩ 保护电阻 -> 原板 PT2041AT 第 1 脚焊盘 (QC -> 原主控 TOUCH_IN)
 *   Arduino D4  -> 模式跳线（悬空=单脉冲自动回弹型；接GND=双脉冲两态拨动型）
 *   Arduino 5V/VCC -> 若为 3.3V Pro Mini 可直接接原板 VBAT_SYS(第5脚)；
 *                     若为 5V Nano/Uno 建议插 USB 供电，且 D3 必须串联 1kΩ~2.2kΩ 限流电阻保护原板！
 *
 * 串口调试命令（波特率 115200，回车发送）：
 *   t        : 立即触发一次按键动作（用于联调测试）
 *   p        : 暂停 / 恢复自动定时
 *   i <秒数> : 运行时动态修改间隔，例如 "i 5" 改为 5 秒测试，"i 60" 改回 60 秒
 *   m 1 / 2  : 切换单脉冲(自动回弹) / 双脉冲(两态拨动)
 *   l h / l  : 切换高电平有效(ACTIVE_HIGH) / 低电平有效(ACTIVE_LOW)
 *   s        : 打印当前配置与运行状态
 */

const uint8_t PIN_TRIG = 3;          // D3 触发信号输出（务必串联 1kΩ 电阻！）
const uint8_t PIN_MODE = 4;          // D4 硬件模式脚（接 GND 为双脉冲）
const uint8_t PIN_LED  = LED_BUILTIN;

// 默认运行参数（均可通过串口实时调整）
bool activeHigh          = true;     // true=高电平触发，false=低电平触发
bool doubleTapMode       = false;    // false=单脉冲，true=双脉冲
bool paused              = false;
unsigned long intervalMs = 60000UL;  // 默认 60 秒
uint16_t pulseWidthMs    = 300;      // 脉冲宽度 300ms
uint16_t doubleTapGapMs  = 600;      // 双脉冲间隔 600ms

unsigned long lastTriggerMs = 0;
uint32_t triggerCount       = 0;
String cmdBuf               = "";

inline uint8_t activeLevel() { return activeHigh ? HIGH : LOW; }
inline uint8_t idleLevel()   { return activeHigh ? LOW  : HIGH; }

void applyIdle() {
  digitalWrite(PIN_TRIG, idleLevel());
}

void sendOnePulse() {
  digitalWrite(PIN_LED, HIGH);
  digitalWrite(PIN_TRIG, activeLevel());
  delay(pulseWidthMs);
  digitalWrite(PIN_TRIG, idleLevel());
  digitalWrite(PIN_LED, LOW);
}

void triggerAction() {
  triggerCount++;
  Serial.print(F("[Trigger #"));
  Serial.print(triggerCount);
  Serial.print(F("] "));
  Serial.print(activeHigh ? F("HIGH") : F("LOW"));
  Serial.println(doubleTapMode ? F(" (Double-Tap)") : F(" (Single-Tap)"));

  sendOnePulse();
  if (doubleTapMode) {
    delay(doubleTapGapMs);
    sendOnePulse();
  }
  lastTriggerMs = millis();
}

void printStatus() {
  Serial.println(F("========== AutoClicker Status =========="));
  Serial.print(F("State    : ")); Serial.println(paused ? F("PAUSED") : F("RUNNING"));
  Serial.print(F("Polarity : ")); Serial.println(activeHigh ? F("ACTIVE_HIGH (0V->3.3V)") : F("ACTIVE_LOW (3.3V->0V)"));
  Serial.print(F("Mode     : ")); Serial.println(doubleTapMode ? F("Mode 2 - Double Tap") : F("Mode 1 - Single Tap"));
  Serial.print(F("Interval : ")); Serial.print(intervalMs / 1000UL); Serial.println(F(" s"));
  Serial.print(F("Count    : ")); Serial.println(triggerCount);
  Serial.println(F("Commands : t | p | i <sec> | m <1|2> | l <h|l> | s"));
  Serial.println(F("========================================"));
}

void handleCommand(String line) {
  line.trim();
  line.toLowerCase();
  if (line.length() == 0) return;

  if (line == "t") {
    triggerAction();
  } else if (line == "p") {
    paused = !paused;
    Serial.println(paused ? F("[OK] Paused.") : F("[OK] Resumed."));
    if (!paused) lastTriggerMs = millis();
  } else if (line == "s") {
    printStatus();
  } else if (line.startsWith("i ")) {
    long sec = line.substring(2).toInt();
    if (sec >= 2 && sec <= 3600) {
      intervalMs = (unsigned long)sec * 1000UL;
      lastTriggerMs = millis();
      Serial.print(F("[OK] Interval set to "));
      Serial.print(sec);
      Serial.println(F(" s"));
    } else {
      Serial.println(F("[ERR] Interval must be 2..3600 seconds."));
    }
  } else if (line == "m 1") {
    doubleTapMode = false;
    Serial.println(F("[OK] Mode = Single-Tap"));
  } else if (line == "m 2") {
    doubleTapMode = true;
    Serial.println(F("[OK] Mode = Double-Tap"));
  } else if (line == "l h") {
    activeHigh = true;
    applyIdle();
    Serial.println(F("[OK] Polarity = ACTIVE_HIGH"));
  } else if (line == "l l") {
    activeHigh = false;
    applyIdle();
    Serial.println(F("[OK] Polarity = ACTIVE_LOW"));
  } else {
    Serial.println(F("[ERR] Unknown cmd. Try: t, p, i 60, m 1, m 2, l h, l l, s"));
  }
}

void setup() {
  pinMode(PIN_TRIG, OUTPUT);
  applyIdle();

  pinMode(PIN_MODE, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  digitalWrite(PIN_LED, LOW);

  // 上电读取硬件模式跳线
  doubleTapMode = (digitalRead(PIN_MODE) == LOW);

  Serial.begin(115200);
  delay(1500); // 等待原板主控初始化完成
  printStatus();
  lastTriggerMs = millis();
}

void loop() {
  while (Serial.available()) {
    char c = (char)Serial.read();
    if (c == '\n' || c == '\r') {
      if (cmdBuf.length() > 0) {
        handleCommand(cmdBuf);
        cmdBuf = "";
      }
    } else {
      cmdBuf += c;
    }
  }

  if (!paused && (millis() - lastTriggerMs >= intervalMs)) {
    triggerAction();
  }
}

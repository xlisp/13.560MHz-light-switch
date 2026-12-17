/*
 * 433M 遥控开关 -> 方案 B 一体化“每 1 分钟自动按键器”固件（免烧录器 USB 直刷版）
 * 适用开发板：ESP32-C3 SuperMini（十几元，直接 Type-C 连电脑在 Arduino IDE 烧录）
 *
 * 硬件接线（对接原板 PT2041AT 拆焊后的焊盘）：
 *   ESP32-C3 5V  -> 接收板 USB 5V 输入正极（建议插着 USB 线长期供电；或接锂电经升压/3.3V）
 *   ESP32-C3 GND -> 接收板 PT2041AT 第 2 脚焊盘 (GND_SYS)
 *   ESP32-C3 IO4 -> 串联 1kΩ 保护电阻 -> 接收板 PT2041AT 第 1 脚焊盘 (QC -> 原主控 TOUCH_IN)
 *   ESP32-C3 IO5 -> 模式选择（悬空=单脉冲自动回弹型；接GND=双脉冲两态拨动型）
 */

#include <Arduino.h>

// ===================== 用户参数配置区 =====================
// 第 1 步万用表实测极性：
//   true  = 高电平有效（未碰弹簧 0V，碰弹簧变 ~3.7V）
//   false = 低电平有效（未碰弹簧 ~3.7V，碰弹簧变 0V）
#define TRIGGER_ACTIVE_HIGH   true

// 自动触发间隔（毫秒），默认 60000ms = 1 分钟
// 如需防规律检测，可打开 RANDOM_JITTER_MS，每次间隔在 55~65 秒间轻微随机抖动
#define INTERVAL_MS           60000UL
#define RANDOM_JITTER_MS      0UL      // 例如改为 5000UL 即 ±5 秒随机间隔

// 单次模拟触摸脉冲宽度（毫秒）
#define PULSE_WIDTH_MS        300

// 双脉冲模式下两次脉冲间隔（毫秒）
#define DOUBLE_TAP_GAP_MS     600
// =========================================================

const int PIN_TRIG = 4;  // GPIO4 输出脉冲
const int PIN_MODE = 5;  // GPIO5 模式选择
const int PIN_LED  = 8;  // ESP32-C3 SuperMini 板载蓝色 LED（低电平点亮）

const int LEVEL_ACTIVE = TRIGGER_ACTIVE_HIGH ? HIGH : LOW;
const int LEVEL_IDLE   = TRIGGER_ACTIVE_HIGH ? LOW  : HIGH;

void sendOnePulse() {
  digitalWrite(PIN_LED, LOW);   // 点亮板载 LED
  digitalWrite(PIN_TRIG, LEVEL_ACTIVE);
  delay(PULSE_WIDTH_MS);
  digitalWrite(PIN_TRIG, LEVEL_IDLE);
  digitalWrite(PIN_LED, HIGH);  // 熄灭板载 LED
}

void setup() {
  pinMode(PIN_TRIG, OUTPUT);
  digitalWrite(PIN_TRIG, LEVEL_IDLE);

  pinMode(PIN_MODE, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  digitalWrite(PIN_LED, HIGH);

  Serial.begin(115200);
  delay(1500); // 等待原板主控初始化
  Serial.println("[AutoClicker] Started! Interval = 60s");
}

void loop() {
  bool doubleTapMode = (digitalRead(PIN_MODE) == LOW);

  Serial.printf("[AutoClicker] Trigger! mode=%s\n", doubleTapMode ? "DOUBLE_TAP" : "SINGLE_TAP");
  sendOnePulse();
  if (doubleTapMode) {
    delay(DOUBLE_TAP_GAP_MS);
    sendOnePulse();
  }

  unsigned long waitMs = INTERVAL_MS;
  if (RANDOM_JITTER_MS > 0) {
    long offset = random(-(long)RANDOM_JITTER_MS, (long)RANDOM_JITTER_MS + 1);
    waitMs = (unsigned long)((long)INTERVAL_MS + offset);
  }
  delay(waitMs);
}

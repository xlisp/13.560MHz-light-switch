/*
 * 433M 遥控开关 -> 方案 B 一体化“每 1 分钟自动按键器”固件
 * 适用芯片：ATtiny85 (内部 1MHz 时钟，工作电压 1.8V ~ 5.5V，可直接接接收板 3.7V 锂电池)
 *
 * 硬件接线（对接原板 PT2041AT 拆焊后的焊盘）：
 *   ATtiny85 Pin 8 (VCC)  -> PT2041AT 第 5 脚焊盘 (VBAT_SYS 3.0~4.2V) + 0.1uF 去耦电容到地
 *   ATtiny85 Pin 4 (GND)  -> PT2041AT 第 2 脚焊盘 (GND_SYS)
 *   ATtiny85 Pin 5 (PB0)  -> 串联 1kΩ 保护电阻 -> PT2041AT 第 1 脚焊盘 (QC -> 原主控 TOUCH_IN)
 *   ATtiny85 Pin 6 (PB1)  -> 模式选择（悬空=单脉冲自动回弹型；接GND=双脉冲两态拨动型）
 *   ATtiny85 Pin 7 (PB2)  -> 可选外接 LED（发脉冲时闪烁）
 *
 * 烧录环境：Arduino IDE + ATTinyCore (Board: ATtiny25/45/85, Clock: 1 MHz internal, B.O.D.: Disabled)
 */

#include <avr/sleep.h>
#include <avr/wdt.h>
#include <avr/power.h>

// ===================== 用户参数配置区 =====================
// 第 1 步万用表实测极性：
//   true  = 高电平有效（未碰弹簧 0V，碰弹簧变 ~3.7V）
//   false = 低电平有效（未碰弹簧 ~3.7V，碰弹簧变 0V）
#define TRIGGER_ACTIVE_HIGH   true

// 自动触发间隔（秒），默认 60 秒（看门狗步进约 8s，实际 7×8s + 4s = 60s）
#define INTERVAL_SECONDS      60

// 单次模拟触摸脉冲宽度（毫秒），推荐 250~400ms
#define PULSE_WIDTH_MS        300

// 若 PB1 接地启用“双脉冲模式（按下->抬起）”，两次脉冲间隔（毫秒）
#define DOUBLE_TAP_GAP_MS     600
// =========================================================

const uint8_t PIN_TRIG = 0; // PB0 (芯片第 5 脚)
const uint8_t PIN_MODE = 1; // PB1 (芯片第 6 脚)
const uint8_t PIN_LED  = 2; // PB2 (芯片第 7 脚，可选)

const uint8_t LEVEL_ACTIVE = TRIGGER_ACTIVE_HIGH ? HIGH : LOW;
const uint8_t LEVEL_IDLE   = TRIGGER_ACTIVE_HIGH ? LOW  : HIGH;

ISR(WDT_vect) {
  // 看门狗唤醒中断，无需额外操作
}

// 进入 Power-Down 深度休眠指定 WDT 预分频档位
void sleepWdt(uint8_t wdtPrescalerBits) {
  MCUSR &= ~(1 << WDRF);
  cli();
  WDTCR |= (1 << WDCE) | (1 << WDE);
  WDTCR = wdtPrescalerBits | (1 << WDIE);
  sei();

  set_sleep_mode(SLEEP_MODE_PWR_DOWN);
  sleep_enable();
  sleep_cpu();
  sleep_disable();

  // 关闭 WDT 防止唤醒后误复位
  cli();
  WDTCR |= (1 << WDCE) | (1 << WDE);
  WDTCR = 0x00;
  sei();
}

// 组合 8s / 4s / 2s / 1s 看门狗休眠，实现任意秒数超低功耗延时
void deepSleepSeconds(uint16_t sec) {
  while (sec >= 8) { sleepWdt((1 << WDP3) | (1 << WDP0)); sec -= 8; } // 8s
  while (sec >= 4) { sleepWdt((1 << WDP3));               sec -= 4; } // 4s
  while (sec >= 2) { sleepWdt((1 << WDP2) | (1 << WDP1) | (1 << WDP0)); sec -= 2; } // 2s
  while (sec >= 1) { sleepWdt((1 << WDP2) | (1 << WDP1)); sec -= 1; } // 1s
}

void sendOnePulse() {
  digitalWrite(PIN_LED, HIGH);
  digitalWrite(PIN_TRIG, LEVEL_ACTIVE);
  delay(PULSE_WIDTH_MS);
  digitalWrite(PIN_TRIG, LEVEL_IDLE);
  digitalWrite(PIN_LED, LOW);
}

void setup() {
  // 关闭 ADC 降低深度休眠电流至 ~5uA
  ADCSRA &= ~(1 << ADEN);
  power_adc_disable();

  pinMode(PIN_TRIG, OUTPUT);
  digitalWrite(PIN_TRIG, LEVEL_IDLE);

  pinMode(PIN_MODE, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  digitalWrite(PIN_LED, LOW);

  // 等待原板主控上电初始化完成
  delay(1500);
}

void loop() {
  // 读取模式引脚：PB1 接 GND 为双脉冲（两态拨动型），悬空为单脉冲（自动回弹型）
  bool doubleTapMode = (digitalRead(PIN_MODE) == LOW);

  sendOnePulse();
  if (doubleTapMode) {
    delay(DOUBLE_TAP_GAP_MS);
    sendOnePulse();
  }

  deepSleepSeconds(INTERVAL_SECONDS);
}

from pathlib import Path
from PIL import Image
import subprocess, tempfile

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DOCS.mkdir(parents=True, exist_ok=True)

CONTENT_W = 2200
CONTENT_H = 1600

body = '''  <defs>
    <style>
      .bg { fill: #0f172a; }
      .panel { fill: #162032; stroke: #334155; stroke-width: 2; rx: 12; }
      .subbox { fill: #111a2b; stroke-width: 1.8; stroke-dasharray: 8,5; rx: 8; }
      .title { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 30px; font-weight: bold; fill: #f8fafc; }
      .subtitle { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 16px; fill: #94a3b8; }
      .sec-title { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 20px; font-weight: bold; }
      .ic-box { fill: #1e293b; stroke-width: 2.4; rx: 6; }
      .ic-top { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 17px; font-weight: bold; fill: #f8fafc; text-anchor: middle; }
      .ic-mid { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 13px; fill: #94a3b8; text-anchor: middle; }
      .pin { font-family: "Menlo", "Monaco", monospace; font-size: 13px; fill: #e2e8f0; }
      .pin-r { font-family: "Menlo", "Monaco", monospace; font-size: 13px; fill: #e2e8f0; text-anchor: end; }
      .lbl { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 14.5px; fill: #e2e8f0; }
      .lbl-sm { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 13px; fill: #94a3b8; }
      .lbl-hi { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 15px; font-weight: bold; fill: #fda4af; }
      .wire { fill: none; stroke: #38bdf8; stroke-width: 2.3; stroke-linecap: round; stroke-linejoin: round; }
      .wire-pwr { fill: none; stroke: #ef4444; stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round; }
      .wire-gnd { fill: none; stroke: #64748b; stroke-width: 2.3; stroke-linecap: round; stroke-linejoin: round; }
      .wire-touch { fill: none; stroke: #f43f5e; stroke-width: 2.8; stroke-linecap: round; stroke-linejoin: round; }
      .wire-grn { fill: none; stroke: #22c55e; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
      .comp-fill { fill: #1e293b; stroke: #e2e8f0; stroke-width: 2; }
    </style>
    <marker id="arr-rose" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#f43f5e"/>
    </marker>
    <marker id="arr-sky" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
    </marker>
  </defs>

  <rect class="bg" x="0" y="0" width="2200" height="2200"/>

  <!-- Header -->
  <rect x="0" y="0" width="2200" height="96" fill="#172033"/>
  <line x1="0" y1="96" x2="2200" y2="96" stroke="#f43f5e" stroke-width="3"/>
  <text x="40" y="44" class="title">方案 B 一体化改装图纸 — 接收端改造成“每 1 分钟自动按键器”</text>
  <text x="40" y="76" class="subtitle">核心思路：拆除原触摸弹簧与 PT2041AT，从 1 脚(QC)焊盘注入 60s 周期脉冲，完整复用原厂锂电充电 + 主控时序 + FM116C 电机驱动</text>

  <!-- ==================== TOP BANNER: PRE-CHECK & BOARD PREP ==================== -->
  <rect class="panel" x="36" y="118" width="2128" height="175" stroke="#f59e0b"/>
  <text x="62" y="152" class="sec-title" fill="#fbbf24">改装前必做 3 步（确保 100% 一次成功、不烧板）</text>

  <!-- Step 1 -->
  <rect x="62" y="170" width="660" height="104" rx="8" fill="#111a2b" stroke="#475569"/>
  <text x="82" y="198" class="lbl" fill="#fde047">第 1 步：万用表测 PT2041AT 第 1 脚(QC)触发电平</text>
  <text x="82" y="224" class="lbl-sm">红表笔接 PT2041AT 左下角 1 脚(QC)，黑表笔接 2 脚(VSS地)：</text>
  <text x="82" y="246" class="lbl-sm" fill="#86efac">• 常态 0V → 碰弹簧变 ~3.7V = 高电平有效 (ACTIVE_HIGH)</text>
  <text x="82" y="266" class="lbl-sm" fill="#7dd3fc">• 常态 ~3.7V → 碰弹簧变 0V = 低电平有效 (ACTIVE_LOW)</text>

  <!-- Step 2 -->
  <rect x="748" y="170" width="660" height="104" rx="8" fill="#111a2b" stroke="#475569"/>
  <text x="768" y="198" class="lbl" fill="#fde047">第 2 步：观察碰一次弹簧的机械臂动作</text>
  <text x="768" y="224" class="lbl-sm">决定定时脉冲是发 1 下还是连发 2 下：</text>
  <text x="768" y="246" class="lbl-sm" fill="#86efac">• 模式 1（自动回弹型）：压下去后自动抬起 → 每 60s 发 1 个脉冲</text>
  <text x="768" y="266" class="lbl-sm" fill="#fda4af">• 模式 2（两态拨动型）：压下后停住 → 每 60s 连发 2 个脉冲(按下+抬起)</text>

  <!-- Step 3 -->
  <rect x="1434" y="170" width="704" height="104" rx="8" fill="#450a0a" stroke="#f43f5e"/>
  <text x="1454" y="198" class="lbl-hi">第 3 步：拆焊准备工作（仅拆 2 个件）</text>
  <text x="1454" y="224" class="lbl-sm" fill="#fecdd3">① 烙铁拆下中间的【电容触摸弹簧】（防止以后外壳误触）</text>
  <text x="1454" y="246" class="lbl-sm" fill="#fecdd3">② 吹下/拆掉【PT2041AT】(或仅挑起第1脚悬空)，避免推挽输出短路</text>
  <text x="1454" y="266" class="lbl-sm" fill="#fde047">③ 留出干净的焊盘：1脚=TRIG注入点，5脚=VBAT(+)，2脚=GND(-)</text>

  <!-- ==================== LEFT PANEL: OPTION B1 (MCU - RECOMMENDED) ==================== -->
  <rect class="panel" x="36" y="316" width="1050" height="845" stroke="#22d3ee"/>
  <rect x="36" y="316" width="1050" height="46" rx="12" fill="#083344"/>
  <text x="60" y="346" class="sec-title" fill="#67e8f9">方案 B-1（强烈推荐）：微型单片机定时核 — ATtiny85 / ESP32-C3 / STC8G</text>

  <!-- B1 Power & Switch -->
  <text x="82" y="392" class="lbl-sm" fill="#f87171">来自原板 PT2041AT 第 5 脚焊盘（或锂电保护后 VBAT_SYS）</text>
  <line class="wire-pwr" x1="82" y1="436" x2="215" y2="436"/>
  <text x="82" y="427" class="pin" fill="#f87171">VBAT (3.0~4.2V)</text>

  <!-- Master Enable Toggle Switch -->
  <g transform="translate(215, 436)">
    <circle cx="0" cy="0" r="4" fill="#facc15"/>
    <circle cx="56" cy="0" r="4" fill="#facc15"/>
    <line stroke="#facc15" stroke-width="3" x1="4" y1="-2" x2="50" y2="-20"/>
    <text x="28" y="22" class="ic-mid" fill="#fde047">SW_EN 拨动开关</text>
    <text x="28" y="40" class="ic-mid">(一键启停，可选)</text>
  </g>
  <path class="wire-pwr" d="M 271 436 L 382 436 L 382 497 L 405 497"/>

  <!-- 100nF Decoupling Cap -->
  <circle fill="#ef4444" cx="345" cy="436" r="4"/>
  <line class="wire-pwr" x1="345" y1="436" x2="345" y2="515"/>
  <line stroke="#e2e8f0" stroke-width="2.5" x1="330" y1="515" x2="360" y2="515"/>
  <line stroke="#e2e8f0" stroke-width="2.5" x1="330" y1="524" x2="360" y2="524"/>
  <line class="wire-gnd" x1="345" y1="524" x2="345" y2="635"/>
  <text x="292" y="522" class="ic-mid">C_dec</text>
  <text x="292" y="540" class="ic-mid">0.1µF</text>

  <!-- ATtiny85 IC Box -->
  <text x="535" y="458" class="ic-top" fill="#67e8f9">U_TMR: ATtiny85 (DIP-8 / SOP-8)</text>
  <rect class="ic-box" x="405" y="472" width="260" height="205" stroke="#22d3ee"/>
  <text x="418" y="542" class="lbl-sm">1.8V~5.5V 宽压</text>
  <text x="418" y="566" class="lbl-sm">内部 RC 时钟</text>
  <text x="418" y="590" class="lbl-sm">休眠 ≈ 5µA</text>

  <text x="416" y="502" class="pin">8: VCC</text>
  <text x="416" y="640" class="pin">4: GND</text>
  <text x="654" y="532" class="pin-r" fill="#fda4af">5: PB0 (TRIG)</text>
  <text x="654" y="600" class="pin-r" fill="#86efac">6: PB1 (MODE)</text>
  <text x="654" y="642" class="pin-r">7: PB2 (LED可选)</text>


  <!-- GND Rail -->
  <path class="wire-gnd" d="M 82 635 L 405 635"/>
  <circle fill="#64748b" cx="345" cy="635" r="4"/>
  <text x="82" y="625" class="pin">GND_SYS (原板 PT2041AT 第 2 脚焊盘)</text>
  <line class="wire-gnd" x1="150" y1="635" x2="150" y2="665"/>
  <line class="wire-gnd" x1="134" y1="665" x2="166" y2="665"/>
  <line class="wire-gnd" x1="140" y1="672" x2="160" y2="672"/>

  <!-- PB1 Mode Jumper -->
  <path class="wire-grn" d="M 665 595 L 725 595 L 725 655 L 760 655"/>
  <rect x="760" y="635" width="270" height="44" rx="6" fill="#0f172a" stroke="#22c55e" stroke-width="1.5"/>
  <text x="895" y="655" class="ic-mid" fill="#86efac">PB1 悬空 = 单脉冲(自动回弹型)</text>
  <text x="895" y="672" class="ic-mid" fill="#fde047">PB1 接 GND = 双脉冲(两态拨动型)</text>

  <!-- PB0 -> 1k Protection Resistor -> Receiver Board Pad 1 (QC) -->
  <path class="wire-touch" d="M 665 527 L 735 527"/>
  <rect class="comp-fill" x="735" y="516" width="68" height="22" stroke="#f43f5e"/>
  <text x="769" y="507" class="ic-mid" fill="#fda4af">R_prot 1kΩ</text>
  <text x="769" y="556" class="ic-mid">限流隔离保护</text>
  <path class="wire-touch" d="M 803 527 L 870 527" marker-end="url(#arr-rose)"/>

  <!-- Target Receiver Board Pad Box -->
  <rect x="875" y="472" width="182" height="118" rx="8" fill="#450a0a" stroke="#f43f5e" stroke-width="2.4"/>
  <text x="966" y="502" class="ic-top" fill="#ffe4e6">焊到接收板</text>
  <text x="966" y="528" class="ic-mid" fill="#fda4af">PT2041AT 第 1 脚</text>
  <text x="966" y="548" class="ic-mid" fill="#fde047">QC 空焊盘</text>
  <text x="966" y="572" class="ic-mid" fill="#cbd5e1">(直通原主控 TOUCH_IN)</text>

  <!-- Timing Waveform Box inside B1 -->
  <rect class="subbox" x="64" y="715" width="994" height="245" stroke="#38bdf8"/>
  <text x="84" y="746" class="lbl" fill="#7dd3fc">输出脉冲时序图（以高电平有效 ACTIVE_HIGH 为例；若实测低有效，代码一键取反）</text>

  <!-- Mode 1 Waveform -->
  <text x="84" y="776" class="lbl-sm" fill="#86efac">模式 1（自动回弹型机械臂 — 每 60 秒按 1 下）：</text>
  <path fill="none" stroke="#4ade80" stroke-width="2.6" d="M 84 838 L 150 838 L 150 806 L 210 806 L 210 838 L 620 838 L 620 806 L 680 806 L 680 838 L 1030 838"/>
  <text x="180" y="798" class="ic-mid" fill="#86efac">300ms</text>
  <text x="415" y="828" class="ic-mid" fill="#94a3b8">←————— 深度休眠 60 秒 —————→</text>
  <text x="650" y="798" class="ic-mid" fill="#86efac">300ms</text>
  <text x="855" y="828" class="ic-mid" fill="#94a3b8">←——— 下一个 60 秒 ———→</text>

  <!-- Mode 2 Waveform -->
  <text x="84" y="876" class="lbl-sm" fill="#fda4af">模式 2（两态拨动型机械臂 — 按下 0.6s 后再发一次脉冲抬起复位，防按键长按死锁）：</text>
  <path fill="none" stroke="#f43f5e" stroke-width="2.6" d="M 84 938 L 150 938 L 150 906 L 195 906 L 195 938 L 255 938 L 255 906 L 300 906 L 300 938 L 680 938 L 680 906 L 725 906 L 725 938 L 785 938 L 785 906 L 830 906 L 830 938 L 1030 938"/>
  <text x="172" y="898" class="ic-mid" fill="#fda4af">按下</text>
  <text x="225" y="953" class="ic-mid" fill="#fde047">0.6s</text>
  <text x="277" y="898" class="ic-mid" fill="#fda4af">抬起</text>
  <text x="490" y="928" class="ic-mid" fill="#94a3b8">←———— 深度休眠 60 秒 ————→</text>
  <text x="755" y="898" class="ic-mid" fill="#fda4af">按下+抬起</text>

  <!-- B1 Pros & BOM -->
  <rect x="64" y="982" width="994" height="156" rx="8" fill="#0f172a" stroke="#334155"/>
  <text x="84" y="1012" class="lbl" fill="#67e8f9">方案 B-1 物料清单（成本约 5~10 元）与优势：</text>
  <text x="84" y="1040" class="lbl-sm">• 主控芯片 3 选 1：① ATtiny85 贴片/直插（最省电最迷你） ② ESP32-C3 SuperMini（自带 USB 免烧录器，10元） ③ Arduino Pro Mini 3.3V</text>
  <text x="84" y="1066" class="lbl-sm">• 阻容件：1kΩ 电阻 ×1，0.1µF (104) 瓷片电容 ×1，微型拨动开关 ×1（可选）</text>
  <text x="84" y="1092" class="lbl-sm" fill="#86efac">• 优势：定时极准（±1%）、待机微安级、支持一键切换高/低有效与单/双脉冲，配套完整代码已放在项目目录 firmware/ 中。</text>
  <text x="84" y="1118" class="lbl-sm" fill="#fde047">• 提示：若用 ESP32-C3 SuperMini，建议直接插着接收板 USB 口 5V 供电（从 USB 5V 接 C3 的 5V 脚，共地即可）。</text>

  <!-- ==================== RIGHT PANEL: OPTION B2 (PURE HARDWARE CMOS 555) ==================== -->
  <rect class="panel" x="1114" y="316" width="1050" height="845" stroke="#a855f7"/>
  <rect x="1114" y="316" width="1050" height="46" rx="12" fill="#2e1065"/>
  <text x="1138" y="346" class="sec-title" fill="#d8b4fe">方案 B-2（纯硬件免编程）：CMOS 低压 555 定时核 — TLC555 / ICM7555</text>

  <!-- Warning about NE555 -->
  <rect x="1140" y="378" width="998" height="46" rx="6" fill="#3b0764" stroke="#c084fc"/>
  <text x="1158" y="407" class="lbl" fill="#f3e8ff">⚠ 关键选型：必须用 CMOS 版 555（TLC555 / ICM7555 / LMC555，支持 2~15V），传统 NE555 需 ≥4.5V，锂电带不动！</text>

  <!-- VCC Rail for 555 -->
  <line class="wire-pwr" x1="1175" y1="455" x2="1775" y2="455"/>
  <text x="1175" y="446" class="pin" fill="#f87171">VBAT_SYS (3.0~4.2V)</text>

  <!-- R1 (4.7k) -->
  <circle fill="#ef4444" cx="1265" cy="455" r="4"/>
  <line class="wire-pwr" x1="1265" y1="455" x2="1265" y2="495"/>
  <rect class="comp-fill" x="1253" y="495" width="24" height="62"/>
  <text x="1244" y="520" class="pin-r" fill="#fde047">R1</text>
  <text x="1244" y="540" class="pin-r" fill="#cbd5e1">4.7kΩ</text>
  <line class="wire" x1="1265" y1="557" x2="1265" y2="605"/>

  <!-- Node Pin 7 (DIS) -->
  <circle fill="#38bdf8" cx="1265" cy="605" r="4.5"/>
  <line class="wire" x1="1265" y1="605" x2="1520" y2="605"/>

  <!-- R2 (820k + 200k pot) in parallel with D1 (1N5819 Schottky) -->
  <line class="wire" x1="1265" y1="605" x2="1265" y2="640"/>
  <rect class="comp-fill" x="1253" y="640" width="24" height="70"/>
  <text x="1244" y="668" class="pin-r" fill="#fde047">R2</text>
  <text x="1244" y="688" class="pin-r" fill="#cbd5e1">820kΩ</text>
  <text x="1244" y="706" class="pin-r" fill="#94a3b8">(可串微调)</text>
  <line class="wire" x1="1265" y1="710" x2="1265" y2="755"/>

  <!-- Schottky Diode D1 parallel to R2 (Anode top -> Cathode bottom) -->
  <path class="wire" d="M 1265 620 L 1355 620 L 1355 660"/>
  <polygon points="1342,660 1368,660 1355,686" fill="#c084fc" stroke="#c084fc" stroke-width="2"/>
  <line stroke="#c084fc" stroke-width="3" x1="1342" y1="686" x2="1368" y2="686"/>
  <path class="wire" d="M 1355 686 L 1355 735 L 1265 735"/>
  <text x="1376" y="668" class="lbl-sm" fill="#d8b4fe">D1: 1N5819</text>
  <text x="1376" y="688" class="lbl-sm">(肖特基低压降)</text>

  <!-- Node Pin 6 / Pin 2 (THR / TRIG) -->
  <circle fill="#38bdf8" cx="1265" cy="755" r="4.5"/>
  <line class="wire" x1="1265" y1="755" x2="1520" y2="755"/>
  <circle fill="#38bdf8" cx="1475" cy="755" r="4"/>
  <path class="wire" d="M 1475 755 L 1475 680 L 1520 680"/>

  <!-- Timing Cap C1 (100uF) to GND -->
  <line class="wire" x1="1265" y1="755" x2="1265" y2="800"/>
  <line stroke="#38bdf8" stroke-width="3" x1="1245" y1="800" x2="1285" y2="800"/>
  <path fill="none" stroke="#38bdf8" stroke-width="3" d="M 1245 816 Q 1265 804 1285 816"/>
  <text x="1238" y="810" class="pin-r" fill="#f87171">+</text>
  <text x="1296" y="808" class="lbl-sm" fill="#7dd3fc">C1: 100µF / 10V</text>
  <text x="1296" y="828" class="lbl-sm">(低漏电钽电容/优质电解)</text>
  <line class="wire-gnd" x1="1265" y1="814" x2="1265" y2="875"/>

  <!-- TLC555 IC Box -->
  <text x="1645" y="518" class="ic-top" fill="#d8b4fe">U_555: TLC555 (DIP-8 / SOP-8)</text>
  <rect class="ic-box" x="1520" y="532" width="250" height="275" stroke="#a855f7"/>
  <text x="1632" y="655" class="ic-mid">CMOS 定时器</text>
  <text x="1632" y="677" class="ic-mid">≈ 170µA</text>
  <text x="1632" y="699" class="ic-mid">免烧录硬件</text>

  <text x="1532" y="566" class="pin">8: VCC</text>
  <text x="1532" y="610" class="pin">7: DIS</text>
  <text x="1532" y="685" class="pin">6: THR</text>
  <text x="1532" y="760" class="pin">2: TRIG</text>
  <text x="1758" y="566" class="pin-r">4: RESET</text>
  <text x="1758" y="660" class="pin-r" fill="#fda4af">3: OUT</text>
  <text x="1758" y="742" class="pin-r">5: CTRL</text>
  <text x="1758" y="790" class="pin-r">1: GND</text>

  <!-- Pin 8 & Pin 4 to VCC -->
  <circle fill="#ef4444" cx="1495" cy="455" r="4"/>
  <path class="wire-pwr" d="M 1495 455 L 1495 561 L 1520 561"/>
  <path class="wire-pwr" d="M 1775 455 L 1795 455 L 1795 561 L 1770 561"/>

  <!-- Pin 5 CTRL 10nF to GND -->
  <path class="wire" d="M 1770 737 L 1825 737 L 1825 775"/>
  <line stroke="#94a3b8" stroke-width="2.2" x1="1812" y1="775" x2="1838" y2="775"/>
  <line stroke="#94a3b8" stroke-width="2.2" x1="1812" y1="783" x2="1838" y2="783"/>
  <line class="wire-gnd" x1="1825" y1="783" x2="1825" y2="875"/>
  <text x="1844" y="784" class="lbl-sm">10nF</text>

  <!-- Pin 1 GND -->
  <path class="wire-gnd" d="M 1770 785 L 1795 785 L 1795 875"/>
  <!-- Bottom GND Bus -->
  <line class="wire-gnd" x1="1175" y1="875" x2="1860" y2="875"/>
  <text x="1175" y="898" class="pin">GND_SYS (接原板 PT2041AT 第 2 脚焊盘)</text>

  <!-- Pin 3 OUT -> 1k Resistor -> Pad 1 -->
  <path class="wire-touch" d="M 1770 655 L 1845 655"/>
  <rect class="comp-fill" x="1845" y="644" width="64" height="22" stroke="#f43f5e"/>
  <text x="1877" y="634" class="ic-mid" fill="#fda4af">1kΩ</text>
  <path class="wire-touch" d="M 1909 655 L 1965 655" marker-end="url(#arr-rose)"/>

  <!-- Target Pad Box -->
  <rect x="1970" y="605" width="168" height="106" rx="8" fill="#450a0a" stroke="#f43f5e" stroke-width="2.4"/>
  <text x="2054" y="634" class="ic-top" fill="#ffe4e6">焊到接收板</text>
  <text x="2054" y="658" class="ic-mid" fill="#fda4af">PT2041AT 第 1 脚</text>
  <text x="2054" y="680" class="ic-mid" fill="#fde047">QC 空焊盘</text>
  <text x="2054" y="700" class="ic-mid">(→ TOUCH_IN)</text>

  <!-- Formula & Polarity Swap Note for B2 -->
  <rect x="1140" y="925" width="998" height="213" rx="8" fill="#0f172a" stroke="#334155"/>
  <text x="1162" y="956" class="lbl" fill="#d8b4fe">TLC555 周期公式与高/低电平适配技巧（无需反相三极管！）：</text>
  <text x="1162" y="986" class="pin">• 充电(输出高)时长 T_HIGH ≈ 0.693 × R1 × C1   |   放电(输出低)时长 T_LOW ≈ 0.693 × R2 × C1</text>
  <text x="1162" y="1016" class="lbl-sm" fill="#86efac">① 若实测原板为【高电平有效】：按上图取 R1 = 4.7kΩ，R2 = 820kΩ → 输出 0.33s 高电平脉冲 + 57s 低电平等待。</text>
  <text x="1162" y="1044" class="lbl-sm" fill="#7dd3fc">② 若实测原板为【低电平有效】：只需将 R1 与 R2 阻值互换（R1=820kΩ，R2=4.7kΩ）→ 输出 0.33s 低电平脉冲 + 57s 高电平等待。</text>
  <text x="1162" y="1074" class="lbl-sm" fill="#fde047">• 注意：方案 B-2 仅适用于【模式 1 自动回弹型】机械臂；若你的开关是两态拨动型，或想精准控时，请选左侧【方案 B-1】。</text>
  <text x="1162" y="1102" class="lbl-sm" fill="#cbd5e1">• 更省事的免焊分立件替代：直接淘宝搜「3V-5V 微型循环定时模块（高/低电平触发）」，电源并接 5 脚/2 脚，信号经 1kΩ 接 1 脚即可。</text>

  <!-- ==================== BOTTOM PANEL: PHYSICAL SOLDER PAD GUIDE ==================== -->
  <rect class="panel" x="36" y="1184" width="2128" height="385" stroke="#475569"/>
  <text x="62" y="1220" class="sec-title" fill="#f8fafc">三、接收端实板焊盘定位图（PT2041AT 拆焊后 6 脚焊盘精确对应表）</text>

  <!-- Enlarged SOT23-6 Footprint Diagram -->
  <g transform="translate(120, 1275)">
    <rect x="0" y="0" width="380" height="260" rx="10" fill="#0f172a" stroke="#475569" stroke-width="2"/>
    <text x="190" y="28" class="ic-mid" fill="#e2e8f0">主板正放（丝印 PT2041AT 正立视角）</text>

    <!-- Chip outline dashed -->
    <rect x="95" y="88" width="190" height="84" rx="4" fill="#1e293b" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6,4"/>
    <line stroke="#f8fafc" stroke-width="4" x1="112" y1="96" x2="112" y2="164"/>
    <text x="200" y="126" class="ic-mid" fill="#cbd5e1">PT2041AT</text>
    <text x="200" y="146" class="ic-mid" fill="#94a3b8">(拆除此芯片)</text>

    <!-- Top pads: 6, 5, 4 -->
    <rect x="115" y="54" width="28" height="32" rx="3" fill="#475569" stroke="#cbd5e1"/>
    <text x="129" y="75" class="ic-mid" fill="#f8fafc">6</text>
    <text x="129" y="47" class="ic-mid">空置</text>

    <rect x="176" y="54" width="28" height="32" rx="3" fill="#dc2626" stroke="#fecaca" stroke-width="2"/>
    <text x="190" y="75" class="ic-mid" fill="#ffffff">5</text>
    <text x="190" y="47" class="ic-mid" fill="#f87171">接 VBAT(+)</text>

    <rect x="237" y="54" width="28" height="32" rx="3" fill="#475569" stroke="#cbd5e1"/>
    <text x="251" y="75" class="ic-mid" fill="#f8fafc">4</text>
    <text x="251" y="47" class="ic-mid">空置</text>

    <!-- Bottom pads: 1, 2, 3 -->
    <rect x="115" y="174" width="28" height="32" rx="3" fill="#e11d48" stroke="#ffe4e6" stroke-width="2.5"/>
    <text x="129" y="195" class="ic-mid" fill="#ffffff">1</text>
    <text x="106" y="226" class="ic-mid" fill="#fda4af">★ 接 TRIG</text>
    <text x="106" y="244" class="ic-mid" fill="#fda4af">(串 1kΩ)</text>

    <rect x="176" y="174" width="28" height="32" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/>
    <text x="190" y="195" class="ic-mid" fill="#ffffff">2</text>
    <text x="190" y="226" class="ic-mid" fill="#cbd5e1">接 GND(-)</text>

    <rect x="237" y="174" width="28" height="32" rx="3" fill="#475569" stroke="#cbd5e1"/>
    <text x="251" y="195" class="ic-mid" fill="#f8fafc">3</text>
    <text x="278" y="226" class="ic-mid" fill="#94a3b8">原接 202</text>
    <text x="278" y="244" class="ic-mid" fill="#94a3b8">(空置)</text>
  </g>

  <!-- Wiring Checklist Table -->
  <rect x="540" y="1250" width="1596" height="295" rx="10" fill="#111a2b" stroke="#334155"/>
  <text x="568" y="1285" class="lbl" fill="#fde047">只需飞 3 根细漆包线/硅胶线即可完成方案 B 全部改造：</text>

  <line x1="568" y1="1302" x2="2108" y2="1302" stroke="#334155"/>
  <text x="580" y="1332" class="lbl" fill="#f87171">① 红线（电源正 VBAT_SYS）</text>
  <text x="870" y="1332" class="lbl">焊在 PT2041AT 第 5 脚（上排中间）或原板 ER1 的 V 焊盘（先测通断） → 接定时板 VCC</text>

  <line x1="568" y1="1352" x2="2108" y2="1352" stroke="#1e293b"/>
  <text x="580" y="1382" class="lbl" fill="#cbd5e1">② 黑线（公共地 GND_SYS）</text>
  <text x="870" y="1382" class="lbl">焊在 PT2041AT 第 2 脚（下排中间）或原板 ER1 的 S 焊盘 → 接定时板 GND</text>

  <line x1="568" y1="1402" x2="2108" y2="1402" stroke="#1e293b"/>
  <text x="580" y="1432" class="lbl" fill="#fda4af">③ 黄/白线（触发信号 TRIG）</text>
  <text x="870" y="1432" class="lbl">定时板输出 → 串联 1kΩ 电阻 → 焊在 PT2041AT 第 1 脚（下排最左，丝印圆点旁）</text>

  <line x1="568" y1="1456" x2="2108" y2="1456" stroke="#334155"/>
  <text x="580" y="1488" class="lbl" fill="#86efac">★ 供电续航建议：</text>
  <text x="745" y="1488" class="lbl-sm" fill="#e2e8f0">每 1 分钟驱动一次马达（单次峰值约 150~300mA × 0.5s），24 小时动作 1440 次，内置小锂电池大约撑 1~2 天。</text>
  <text x="745" y="1518" class="lbl-sm" fill="#fde047">建议平时长期插着一根 USB-5V 线给接收板供电（原板 57CL 充电芯片会自动浮充维护电池，随时拔线也能继续工作）。</text>
'''

svg_tight = f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{CONTENT_W}" height="{CONTENT_H}" viewBox="0 0 {CONTENT_W} {CONTENT_H}">\n{body}\n</svg>\n'
(DOCS / "03_方案B改装接线图.svg").write_text(svg_tight, encoding="utf-8")

with tempfile.TemporaryDirectory() as tmpdir:
    tmp_svg = Path(tmpdir) / "tmp_planb.svg"
    svg_sq = f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{CONTENT_W}" height="{CONTENT_W}" viewBox="0 0 {CONTENT_W} {CONTENT_W}">\n{body}\n</svg>\n'
    tmp_svg.write_text(svg_sq, encoding="utf-8")

    subprocess.run(["qlmanage", "-t", "-s", str(CONTENT_W), "-o", tmpdir, str(tmp_svg)], check=True)
    im = Image.open(str(tmp_svg) + ".png")
    cropped = im.crop((0, 0, CONTENT_W, CONTENT_H))
    out_png = DOCS / "03_方案B改装接线图.png"
    cropped.save(out_png)
    print("Saved Plan B PNG:", out_png, cropped.size)

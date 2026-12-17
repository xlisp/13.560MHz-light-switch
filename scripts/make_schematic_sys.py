from PIL import Image
import subprocess, os

CONTENT_W = 2200
CONTENT_H = 1520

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
      .wire { fill: none; stroke: #38bdf8; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
      .wire-pwr { fill: none; stroke: #ef4444; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
      .wire-gnd { fill: none; stroke: #64748b; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
      .wire-rf { fill: none; stroke: #a855f7; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
      .wire-mot { fill: none; stroke: #22c55e; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
      .wire-touch { fill: none; stroke: #f43f5e; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
      .comp-fill { fill: #1e293b; stroke: #e2e8f0; stroke-width: 2; }
    </style>
    <marker id="arr-sky" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/>
    </marker>
    <marker id="arr-purp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#a855f7"/>
    </marker>
    <marker id="arr-rose" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#f43f5e"/>
    </marker>
    <marker id="arr-grn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#22c55e"/>
    </marker>
  </defs>

  <rect class="bg" x="0" y="0" width="2200" height="2200"/>

  <!-- Header -->
  <rect x="0" y="0" width="2200" height="96" fill="#172033"/>
  <line x1="0" y1="96" x2="2200" y2="96" stroke="#38bdf8" stroke-width="3"/>
  <text x="40" y="44" class="title">433.92MHz 无线遥控机械开关 — 完整系统电路原理图（发射端 + 接收端）</text>
  <text x="40" y="76" class="subtitle">基于实拍主板 DCYK-V1（发射）与 HPDZ HWSP-V1（接收）逆向还原  |  红=电源  灰=地线  紫=433M射频  玫红=方案B触摸注入通道  绿=马达驱动</text>

  <!-- ==================== TOP SECTION: TRANSMITTER ==================== -->
  <rect class="panel" x="36" y="120" width="2128" height="350"/>
  <text x="60" y="156" class="sec-title" fill="#4ade80">一、发射端电路原理图（PCB: DCYK-V1，单键 433.92MHz 发射遥控器）</text>

  <!-- Battery CR2032 -->
  <g transform="translate(115, 270)">
    <line class="wire-pwr" x1="0" y1="-55" x2="0" y2="0"/>
    <line stroke="#ef4444" stroke-width="4" x1="-26" y1="0" x2="26" y2="0"/>
    <line stroke="#94a3b8" stroke-width="2.5" x1="-14" y1="12" x2="14" y2="12"/>
    <line stroke="#ef4444" stroke-width="4" x1="-26" y1="24" x2="26" y2="24"/>
    <line stroke="#94a3b8" stroke-width="2.5" x1="-14" y1="36" x2="14" y2="36"/>
    <line class="wire-gnd" x1="0" y1="36" x2="0" y2="85"/>
    <line class="wire-gnd" x1="-18" y1="85" x2="18" y2="85"/>
    <line class="wire-gnd" x1="-11" y1="92" x2="11" y2="92"/>
    <line class="wire-gnd" x1="-5" y1="99" x2="5" y2="99"/>
    <text x="-38" y="-8" class="lbl" fill="#f87171">+</text>
    <text x="-38" y="45" class="lbl" fill="#94a3b8">-</text>
    <text x="36" y="12" class="lbl">CR2032</text>
    <text x="36" y="34" class="lbl-sm">3V 纽扣电池</text>
  </g>

  <!-- Power rail to SW0 & TX IC -->
  <path class="wire-pwr" d="M 115 215 L 555 215 L 555 268"/>
  <circle fill="#ef4444" cx="290" cy="215" r="4"/>
  <path class="wire-pwr" d="M 290 215 L 290 315 L 330 315"/>

  <!-- SW0 Tactile Switch -->
  <g transform="translate(330, 315)">
    <circle cx="0" cy="0" r="4" fill="#facc15"/>
    <circle cx="64" cy="0" r="4" fill="#facc15"/>
    <line stroke="#facc15" stroke-width="3" x1="4" y1="-2" x2="56" y2="-22"/>
    <line stroke="#facc15" stroke-width="2" x1="32" y1="-15" x2="32" y2="-32"/>
    <line stroke="#facc15" stroke-width="3" x1="18" y1="-32" x2="46" y2="-32"/>
    <text x="32" y="28" class="ic-mid" fill="#fde047">SW0 红色轻触按键</text>
    <text x="32" y="46" class="ic-mid">按下触发编码发射</text>
  </g>
  <path class="wire" d="M 394 315 L 548 315" marker-end="url(#arr-sky)"/>

  <!-- TX IC (SOP-8) — title sits cleanly ABOVE box -->
  <text x="690" y="218" class="ic-top" fill="#38bdf8">U1: 433M 编码+发射二合一 IC (SOP-8)</text>
  <rect class="ic-box" x="555" y="232" width="270" height="175" stroke="#38bdf8"/>
  <text x="690" y="295" class="ic-mid">内置固定码编码器</text>
  <text x="690" y="317" class="ic-mid">+ 32× PLL 锁相环</text>
  <text x="690" y="339" class="ic-mid">+ ASK 射频功放</text>
  <text x="566" y="272" class="pin">VDD</text>
  <text x="566" y="320" class="pin">KEY_IN</text>
  <text x="566" y="382" class="pin">GND</text>
  <text x="814" y="272" class="pin-r">RF_OUT</text>
  <text x="814" y="330" class="pin-r">XTAL</text>
  <text x="814" y="382" class="pin-r">LED_DRV</text>

  <!-- TX IC GND -->
  <path class="wire-gnd" d="M 555 377 L 495 377 L 495 408"/>
  <line class="wire-gnd" x1="478" y1="408" x2="512" y2="408"/>
  <line class="wire-gnd" x1="485" y1="415" x2="505" y2="415"/>

  <!-- Crystal Y1 13.560MHz -->
  <path class="wire" d="M 825 325 L 910 325"/>
  <g transform="translate(910, 305)">
    <rect x="14" y="0" width="12" height="40" fill="none" stroke="#c084fc" stroke-width="2.4"/>
    <line stroke="#c084fc" stroke-width="2.4" x1="6" y1="4" x2="6" y2="36"/>
    <line stroke="#c084fc" stroke-width="2.4" x1="34" y1="4" x2="34" y2="36"/>
    <line class="wire" x1="0" y1="20" x2="6" y2="20"/>
    <line class="wire-gnd" x1="34" y1="20" x2="56" y2="20"/>
    <line class="wire-gnd" x1="56" y1="20" x2="56" y2="46"/>
    <line class="wire-gnd" x1="44" y1="46" x2="68" y2="46"/>
    <text x="74" y="14" class="lbl-sm" fill="#d8b4fe">Y1: 13.560MHz 晶振</text>
    <text x="74" y="34" class="lbl-sm" fill="#c084fc">×32 = 433.92MHz</text>
  </g>

  <!-- TX LED + R1 -->
  <path class="wire" d="M 825 377 L 895 377"/>
  <rect class="comp-fill" x="895" y="366" width="56" height="22"/>
  <text x="923" y="406" class="ic-mid">R1 (2kΩ)</text>
  <line class="wire" x1="951" y1="377" x2="998" y2="377"/>
  <polygon points="998,365 998,389 1022,377" fill="#4ade80" stroke="#4ade80" stroke-width="2"/>
  <line stroke="#4ade80" stroke-width="2.5" x1="1022" y1="365" x2="1022" y2="389"/>
  <text x="1010" y="409" class="ic-mid" fill="#4ade80">发射 LED</text>
  <path class="wire-gnd" d="M 1022 377 L 1062 377 L 1062 408"/>
  <line class="wire-gnd" x1="1048" y1="408" x2="1076" y2="408"/>
  <line class="wire-gnd" x1="1054" y1="415" x2="1070" y2="415"/>

  <!-- RF Matching Network L1/L2/C4 -> PCB Antenna -->
  <path class="wire-rf" d="M 825 267 L 915 267"/>
  <path class="wire-rf" d="M 915 267 q 8 -14 16 0 q 8 -14 16 0 q 8 -14 16 0 q 8 -14 16 0"/>
  <text x="947" y="246" class="ic-mid" fill="#c084fc">L1</text>
  <line class="wire-rf" x1="979" y1="267" x2="1085" y2="267"/>
  <circle fill="#a855f7" cx="1032" cy="267" r="3.5"/>
  <line class="wire-rf" x1="1032" y1="267" x2="1032" y2="288"/>
  <line stroke="#c084fc" stroke-width="2.5" x1="1018" y1="288" x2="1046" y2="288"/>
  <line stroke="#c084fc" stroke-width="2.5" x1="1018" y1="296" x2="1046" y2="296"/>
  <line class="wire-gnd" x1="1032" y1="296" x2="1032" y2="314"/>
  <line class="wire-gnd" x1="1020" y1="314" x2="1044" y2="314"/>
  <text x="1054" y="299" class="lbl-sm">C4 (7pF)</text>

  <path class="wire-rf" d="M 1085 267 q 8 -14 16 0 q 8 -14 16 0 q 8 -14 16 0 q 8 -14 16 0"/>
  <text x="1117" y="246" class="ic-mid" fill="#c084fc">L2 (24nH)</text>
  <line class="wire-rf" x1="1149" y1="267" x2="1245" y2="267"/>

  <g transform="translate(1245, 267)">
    <line class="wire-rf" x1="0" y1="0" x2="0" y2="-44"/>
    <line class="wire-rf" x1="-18" y1="-64" x2="0" y2="-40"/>
    <line class="wire-rf" x1="18" y1="-64" x2="0" y2="-40"/>
    <line class="wire-rf" x1="0" y1="-64" x2="0" y2="-40"/>
    <text x="24" y="-42" class="lbl" fill="#d8b4fe">PCB 蛇形发射天线</text>
  </g>

  <!-- Wireless RF Wave Link Box -->
  <rect x="1450" y="195" width="680" height="230" rx="12" fill="#1e1b4b" stroke="#8b5cf6" stroke-width="2" stroke-dasharray="10,6"/>
  <text x="1790" y="242" class="sec-title" fill="#c4b5fd" text-anchor="middle">433.92MHz ASK/OOK 无线射频通道</text>
  <path fill="none" stroke="#a855f7" stroke-width="3" d="M 1510 298 q 22 -30 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0"/>
  <text x="1790" y="352" class="lbl" text-anchor="middle" fill="#e9d5ff">调制方式：幅移键控 (ASK/OOK) 固定编码脉冲</text>
  <text x="1790" y="384" class="lbl-hi" text-anchor="middle">★ 采用【方案 B】改装后：直接由本地定时器从接收端触摸通道注入，不再依赖本发射端</text>

  <!-- ==================== BOTTOM SECTION: RECEIVER ==================== -->
  <rect class="panel" x="36" y="500" width="2128" height="985"/>
  <text x="60" y="538" class="sec-title" fill="#38bdf8">二、接收端（马达端）完整电路原理图（PCB: HPDZ HWSP-V1，含充电/保护/射频/触摸/马达驱动）</text>

  <!-- Dashed Block 1: RF Receiver -->
  <rect class="subbox" x="62" y="565" width="680" height="325" stroke="#8b5cf6"/>
  <text x="80" y="594" class="lbl" fill="#c4b5fd">① 433.92MHz 超外差无线接收模块</text>

  <!-- RX Antenna -->
  <g transform="translate(110, 720)">
    <line class="wire-rf" x1="0" y1="0" x2="0" y2="-45"/>
    <line class="wire-rf" x1="-16" y1="-62" x2="0" y2="-38"/>
    <line class="wire-rf" x1="16" y1="-62" x2="0" y2="-38"/>
    <line class="wire-rf" x1="0" y1="-62" x2="0" y2="-38"/>
    <text x="0" y="25" class="ic-mid" fill="#c4b5fd">PCB 蛇形</text>
    <text x="0" y="43" class="ic-mid" fill="#c4b5fd">接收天线</text>
  </g>
  <line class="wire-rf" x1="110" y1="720" x2="162" y2="720"/>
  <rect x="162" y="695" width="90" height="50" rx="6" fill="#1e293b" stroke="#a855f7" stroke-width="2"/>
  <text x="207" y="717" class="ic-mid" fill="#d8b4fe">LC 匹配</text>
  <text x="207" y="735" class="ic-mid">滤波网络</text>
  <line class="wire-rf" x1="252" y1="720" x2="316" y2="720" marker-end="url(#arr-purp)"/>

  <!-- 012 Superhet RX IC — title ABOVE box -->
  <text x="442" y="628" class="ic-top" fill="#38bdf8">U_RF: 012 超外差接收 IC (SOP-8)</text>
  <rect class="ic-box" x="322" y="640" width="240" height="175" stroke="#38bdf8"/>
  <text x="442" y="704" class="ic-mid">丝印 2423JCM281</text>
  <text x="442" y="726" class="ic-mid">SYN480R 兼容架构</text>
  <text x="442" y="748" class="ic-mid">LO 432.68M / IF 1.24M</text>
  <text x="332" y="675" class="pin">VDD</text>
  <text x="332" y="725" class="pin">ANT</text>
  <text x="332" y="790" class="pin">GND</text>
  <text x="552" y="695" class="pin-r">DATA_OUT</text>
  <text x="552" y="772" class="pin-r">XTAL</text>

  <!-- 13.52127MHz Crystal -->
  <line class="wire" x1="562" y1="767" x2="612" y2="767"/>
  <g transform="translate(612, 747)">
    <rect x="12" y="0" width="12" height="40" fill="none" stroke="#c084fc" stroke-width="2.4"/>
    <line stroke="#c084fc" stroke-width="2.4" x1="5" y1="4" x2="5" y2="36"/>
    <line stroke="#c084fc" stroke-width="2.4" x1="31" y1="4" x2="31" y2="36"/>
    <line class="wire" x1="0" y1="20" x2="5" y2="20"/>
    <line class="wire-gnd" x1="31" y1="20" x2="52" y2="20"/>
    <line class="wire-gnd" x1="52" y1="20" x2="52" y2="48"/>
    <line class="wire-gnd" x1="40" y1="48" x2="64" y2="48"/>
    <text x="20" y="68" class="ic-mid" fill="#d8b4fe">13.52127MHz</text>
    <text x="20" y="86" class="ic-mid">接收专用晶振</text>
  </g>
  <!-- 012 power & gnd -->
  <path class="wire-pwr" d="M 322 670 L 288 670 L 288 632"/>
  <text x="288" y="622" class="ic-mid" fill="#f87171">VBAT_SYS</text>
  <path class="wire-gnd" d="M 322 785 L 288 785 L 288 830"/>
  <line class="wire-gnd" x1="274" y1="830" x2="302" y2="830"/>
  <line class="wire-gnd" x1="280" y1="837" x2="296" y2="837"/>

  <!-- Dashed Block 2: Touch Sensor (PLAN B INJECTION!) -->
  <rect class="subbox" x="62" y="915" width="680" height="275" stroke="#f43f5e"/>
  <text x="80" y="945" class="lbl-hi">② 本地电容触摸模块（★ 方案 B 核心改装切入点）</text>

  <!-- Touch Spring -->
  <g transform="translate(110, 1065)">
    <circle cx="0" cy="0" r="26" fill="none" stroke="#fb923c" stroke-width="2.5"/>
    <circle cx="0" cy="0" r="16" fill="none" stroke="#fb923c" stroke-width="2"/>
    <circle cx="0" cy="0" r="7" fill="none" stroke="#fb923c" stroke-width="1.8"/>
    <text x="0" y="48" class="ic-mid" fill="#fdba74">触摸弹簧</text>
    <text x="0" y="66" class="ic-mid" fill="#fda4af">(方案B拆除)</text>
  </g>
  <line class="wire-touch" x1="136" y1="1065" x2="188" y2="1065"/>
  <rect class="comp-fill" x="188" y="1054" width="56" height="22"/>
  <text x="216" y="1095" class="ic-mid">202 (2kΩ)</text>
  <line class="wire-touch" x1="244" y1="1065" x2="322" y2="1065"/>

  <!-- PT2041AT IC — title ABOVE box -->
  <text x="452" y="982" class="ic-top" fill="#fda4af">UF: PT2041AT 触摸 IC (SOT23-6)</text>
  <rect class="ic-box" x="322" y="994" width="260" height="170" stroke="#f43f5e"/>
  <text x="452" y="1065" class="ic-mid">单通道电容检测</text>
  <text x="452" y="1087" class="ic-mid">2.4V~5.5V / 2µA</text>
  <text x="332" y="1028" class="pin">5: VDD</text>
  <text x="332" y="1070" class="pin">3: TCH</text>
  <text x="332" y="1135" class="pin">2: VSS</text>
  <text x="572" y="1038" class="pin-r" fill="#fda4af">1: QC(输出)</text>
  <text x="572" y="1115" class="pin-r">4: AHLB</text>
  <text x="572" y="1138" class="pin-r">6: TOG (悬空)</text>

  <!-- PT2041AT VDD & GND -->
  <path class="wire-pwr" d="M 322 1023 L 285 1023 L 285 985"/>
  <text x="285" y="975" class="ic-mid" fill="#f87171">VBAT_SYS</text>
  <path class="wire-gnd" d="M 322 1130 L 285 1130 L 285 1162"/>
  <line class="wire-gnd" x1="270" y1="1162" x2="300" y2="1162"/>

  <!-- ER1 IR Reserved note -->
  <rect x="62" y="1215" width="680" height="84" rx="8" fill="#111a2b" stroke="#475569" stroke-width="1.5" stroke-dasharray="6,4"/>
  <text x="82" y="1248" class="lbl" fill="#cbd5e1">③ 预留红外接收焊盘 ER1（空焊）：V = 系统电源正  |  D = 红外数据  |  S = 地线 GND</text>
  <text x="82" y="1276" class="lbl-sm">提示：ER1 的 V 与 S 焊盘面积较大，方便用万用表测量电压或作为辅助测试/取电参考点（焊前需实测通断）。</text>

  <!-- ==================== CENTER: MAIN MCU ==================== -->
  <rect class="subbox" x="785" y="565" width="490" height="625" stroke="#22d3ee"/>
  <text x="806" y="594" class="lbl" fill="#67e8f9">④ 核心控制单元（方案 B 完全复用原厂时序）</text>

  <!-- Data wires into MCU -->
  <path class="wire" d="M 562 690 L 868 690" marker-end="url(#arr-sky)"/>
  <text x="655" y="678" class="lbl-sm" fill="#7dd3fc">433M 解调码流</text>

  <path class="wire-touch" d="M 582 1033 L 762 1033 L 762 805 L 868 805" marker-end="url(#arr-rose)"/>
  <g transform="translate(675, 1033)">
    <rect x="-64" y="-42" width="128" height="28" rx="5" fill="#881337" stroke="#f43f5e" stroke-width="1.8"/>
    <text x="0" y="-23" class="ic-mid" fill="#ffe4e6">★ 方案B 注入点</text>
    <circle cx="0" cy="0" r="6" fill="#f43f5e" stroke="#ffffff" stroke-width="2"/>
  </g>

  <!-- Unmarked SOP-8 MCU — title ABOVE box -->
  <text x="1038" y="642" class="ic-top" fill="#67e8f9">U_MCU: 无丝印主控单片机 (SOP-8)</text>
  <rect class="ic-box" x="875" y="655" width="326" height="275" stroke="#22d3ee"/>
  <text x="1038" y="742" class="ic-mid">低功耗 8 位 MCU</text>
  <text x="1038" y="766" class="ic-mid">解码 433M / 响应触摸</text>
  <text x="1038" y="790" class="ic-mid">自动执行：正转按压→反转复位</text>
  <text x="1038" y="814" class="ic-mid">内置防堵转保护</text>

  <text x="886" y="695" class="pin">RF_DATA</text>
  <text x="886" y="810" class="pin" fill="#fda4af">TOUCH_IN</text>
  <text x="886" y="875" class="pin">VDD</text>
  <text x="886" y="908" class="pin">GND</text>
  <text x="1190" y="695" class="pin-r" fill="#86efac">MOT_IN1</text>
  <text x="1190" y="755" class="pin-r" fill="#86efac">MOT_IN2</text>
  <text x="1190" y="880" class="pin-r">LED_OUT</text>

  <!-- MCU VDD / GND neat rails -->
  <path class="wire-pwr" d="M 875 870 L 826 870 L 826 840"/>
  <text x="826" y="830" class="ic-mid" fill="#f87171">VBAT_SYS</text>
  <path class="wire-gnd" d="M 875 903 L 826 903 L 826 942"/>
  <line class="wire-gnd" x1="812" y1="942" x2="840" y2="942"/>
  <line class="wire-gnd" x1="818" y1="949" x2="834" y2="949"/>

  <!-- Blue Status LED -->
  <path class="wire" d="M 1201 875 L 1236 875 L 1236 1020 L 1146 1020"/>
  <rect class="comp-fill" x="1086" y="1009" width="60" height="22"/>
  <text x="1116" y="1050" class="ic-mid">202 (2kΩ)</text>
  <line class="wire" x1="1086" y1="1020" x2="1040" y2="1020"/>
  <polygon points="1040,1008 1040,1032 1016,1020" fill="#38bdf8" stroke="#38bdf8" stroke-width="2"/>
  <line stroke="#38bdf8" stroke-width="2.5" x1="1016" y1="1008" x2="1016" y2="1032"/>
  <text x="1028" y="1054" class="ic-mid" fill="#38bdf8">工作蓝灯</text>
  <path class="wire-gnd" d="M 1016 1020 L 976 1020 L 976 1058"/>
  <line class="wire-gnd" x1="962" y1="1058" x2="990" y2="1058"/>
  <line class="wire-gnd" x1="968" y1="1065" x2="984" y2="1065"/>

  <!-- ==================== RIGHT: MOTOR DRIVER + MOTOR ==================== -->
  <rect class="subbox" x="1315" y="565" width="820" height="625" stroke="#22c55e"/>
  <text x="1338" y="594" class="lbl" fill="#86efac">⑤ H 桥电机驱动与机械执行机构</text>

  <!-- IN1 / IN2 lines from MCU to FM116C -->
  <path class="wire-mot" d="M 1201 690 L 1380 690" marker-end="url(#arr-grn)"/>
  <path class="wire-mot" d="M 1201 750 L 1380 750" marker-end="url(#arr-grn)"/>

  <!-- FM116C H-Bridge IC — title ABOVE box -->
  <text x="1517" y="642" class="ic-top" fill="#86efac">U_MOT: FM116C 电机驱动 (SOT23-6)</text>
  <rect class="ic-box" x="1385" y="655" width="265" height="205" stroke="#22c55e"/>
  <text x="1517" y="726" class="ic-mid">单通道 H 桥</text>
  <text x="1517" y="748" class="ic-mid">2.5V~5.0V</text>
  <text x="1517" y="770" class="ic-mid">持续 500~600mA</text>
  <text x="1396" y="695" class="pin">2: IN1</text>
  <text x="1396" y="755" class="pin">3: IN2</text>
  <text x="1396" y="810" class="pin">5: VDD</text>
  <text x="1396" y="842" class="pin">4: GND</text>
  <text x="1638" y="695" class="pin-r" fill="#86efac">6: OUT1</text>
  <text x="1638" y="775" class="pin-r" fill="#86efac">1: OUT2</text>

  <!-- FM116C VDD/GND -->
  <path class="wire-pwr" d="M 1385 805 L 1348 805 L 1348 776"/>
  <text x="1348" y="768" class="ic-mid" fill="#f87171">VBAT</text>
  <path class="wire-gnd" d="M 1385 837 L 1348 837 L 1348 872"/>
  <line class="wire-gnd" x1="1334" y1="872" x2="1362" y2="872"/>

  <!-- Motor suppression caps + Motor -->
  <path class="wire-mot" d="M 1650 690 L 1855 690 L 1855 715"/>
  <path class="wire-mot" d="M 1650 770 L 1855 770 L 1855 745"/>

  <circle fill="#22c55e" cx="1750" cy="690" r="3.5"/>
  <circle fill="#22c55e" cx="1750" cy="770" r="3.5"/>
  <line class="wire-mot" x1="1750" y1="690" x2="1750" y2="725"/>
  <line stroke="#86efac" stroke-width="2.5" x1="1735" y1="725" x2="1765" y2="725"/>
  <line stroke="#86efac" stroke-width="2.5" x1="1735" y1="735" x2="1765" y2="735"/>
  <line class="wire-mot" x1="1750" y1="735" x2="1750" y2="770"/>
  <text x="1750" y="672" class="ic-mid">抗火花滤波电容</text>

  <!-- DC Motor Circle -->
  <g transform="translate(1930, 730)">
    <line class="wire-mot" x1="-75" y1="-15" x2="-48" y2="-15"/>
    <line class="wire-mot" x1="-75" y1="15" x2="-48" y2="15"/>
    <circle cx="0" cy="0" r="48" fill="#14532d" stroke="#4ade80" stroke-width="3"/>
    <text x="0" y="12" font-family="Menlo, sans-serif" font-size="36" font-weight="bold" fill="#dcfce7" text-anchor="middle">M</text>
    <text x="0" y="74" class="lbl" text-anchor="middle" fill="#86efac">微型直流减速马达</text>
    <text x="0" y="96" class="lbl-sm" text-anchor="middle">（位于背面，驱动机械拨臂）</text>
  </g>

  <!-- FM116C Truth Table -->
  <rect x="1352" y="925" width="750" height="232" rx="8" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>
  <text x="1376" y="958" class="lbl" fill="#86efac">FM116C 真值表 &amp; 原厂马达保护逻辑：</text>
  <text x="1376" y="990" class="pin">• IN1=0, IN2=0  →  高阻待机 (Standby，静态电流 &lt; 1µA)</text>
  <text x="1376" y="1018" class="pin">• IN1=1, IN2=0  →  马达正转（机械臂下压电脑按键）</text>
  <text x="1376" y="1046" class="pin">• IN1=0, IN2=1  →  马达反转（机械臂抬起复位）</text>
  <text x="1376" y="1074" class="pin">• IN1=1, IN2=1  →  主动刹车 (Active Brake，快速停转)</text>
  <text x="1376" y="1114" class="lbl-sm" fill="#fde047">★ 方案 B 核心优势：保留原厂 MCU 与 FM116C，直接复用原厂调好的按压时长与防堵转保护，</text>
  <text x="1376" y="1136" class="lbl-sm" fill="#fde047">   只需每 60 秒给 TOUCH_IN 发一次脉冲，安全可靠且绝不烧马达。</text>

  <!-- ==================== BOTTOM: POWER / CHARGER / PROTECTION ==================== -->
  <rect class="subbox" x="785" y="1215" width="1350" height="240" stroke="#eab308"/>
  <text x="808" y="1245" class="lbl" fill="#fde047">⑥ USB 充电管理与单节锂电池供电系统（全板电源总线 VBAT_SYS 与 GND_SYS 来源）</text>

  <!-- USB 5V Input -->
  <rect x="815" y="1290" width="125" height="90" rx="6" fill="#1e293b" stroke="#facc15" stroke-width="2"/>
  <text x="877" y="1325" class="ic-top" fill="#fde047">USB 5V</text>
  <text x="877" y="1348" class="ic-mid">充电接口</text>
  <text x="877" y="1367" class="ic-mid">(底部4孔)</text>

  <line class="wire-pwr" x1="940" y1="1335" x2="1020" y2="1335"/>
  <text x="980" y="1323" class="ic-mid" fill="#f87171">5V_IN</text>

  <!-- 57CL Charger IC -->
  <rect class="ic-box" x="1025" y="1272" width="230" height="128" stroke="#facc15"/>
  <text x="1140" y="1306" class="ic-top" fill="#fde047">57CL 锂电充电 IC</text>
  <text x="1140" y="1330" class="ic-mid">SOT23-6 (5057/TP4057)</text>
  <text x="1140" y="1352" class="ic-mid">4.2V 恒流/恒压线性充电</text>
  <text x="1140" y="1374" class="ic-mid">红灯(充电中) / 蓝灯(充满)</text>

  <line class="wire-pwr" x1="1255" y1="1335" x2="1355" y2="1335"/>
  <text x="1305" y="1323" class="ic-mid" fill="#f87171">BAT+</text>

  <!-- Li-ion Battery -->
  <rect x="1360" y="1288" width="165" height="96" rx="8" fill="#1c1917" stroke="#fb923c" stroke-width="2.4"/>
  <text x="1442" y="1324" class="ic-top" fill="#fdba74">3.7V 锂电池</text>
  <text x="1442" y="1348" class="ic-mid">单节软包锂电</text>
  <text x="1442" y="1368" class="ic-mid">满电 4.2V / 截止 3.0V</text>

  <!-- R302b Protection IC -->
  <line class="wire-pwr" x1="1525" y1="1318" x2="1605" y2="1318"/>
  <line class="wire-gnd" x1="1525" y1="1358" x2="1605" y2="1358"/>
  <rect class="ic-box" x="1610" y="1272" width="245" height="128" stroke="#fbbf24"/>
  <text x="1732" y="1306" class="ic-top" fill="#fcd34d">R302b 锂电保护 IC</text>
  <text x="1732" y="1330" class="ic-mid">SOT23-5 二合一 (内置MOS)</text>
  <text x="1732" y="1352" class="ic-mid">+ 101 (100Ω) 采样电阻</text>
  <text x="1732" y="1374" class="ic-mid">过充 / 过放 / 过流 / 短路保护</text>

  <!-- Protected System Rail Output -->
  <line class="wire-pwr" x1="1855" y1="1318" x2="1905" y2="1318"/>
  <line class="wire-gnd" x1="1855" y1="1358" x2="1905" y2="1358"/>
  <rect x="1905" y="1276" width="210" height="120" rx="8" fill="#450a0a" stroke="#ef4444" stroke-width="2.2"/>
  <text x="2010" y="1308" class="ic-top" fill="#fecaca">系统供电总线</text>
  <text x="2010" y="1332" class="ic-mid" fill="#fca5a5">VBAT_SYS (3.0~4.2V)</text>
  <text x="2010" y="1354" class="ic-mid" fill="#cbd5e1">GND_SYS (系统地)</text>
  <text x="2010" y="1378" class="ic-mid" fill="#fde047">★ 供全板 + 方案B定时模块</text>
'''

# Write clean tight SVG for vector viewing
svg_tight = f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{CONTENT_W}" height="{CONTENT_H}" viewBox="0 0 {CONTENT_W} {CONTENT_H}">\n{body}\n</svg>\n'
with open("/Users/xlisp/PyPro/13.560MHz-light-switch/docs/02_完整系统电路原理图.svg", "w", encoding="utf-8") as f:
    f.write(svg_tight)

# Write square-padded SVG for macOS qlmanage to avoid aspect crop
tmp_svg = "/Users/xlisp/.gemini/antigravity-cli/brain/e8d309ec-554d-4c7e-b637-4440f2073590/scratch/tmp_sys.svg"
svg_sq = f'<?xml version="1.0" encoding="UTF-8"?>\n<svg xmlns="http://www.w3.org/2000/svg" width="{CONTENT_W}" height="{CONTENT_W}" viewBox="0 0 {CONTENT_W} {CONTENT_W}">\n{body}\n</svg>\n'
with open(tmp_svg, "w", encoding="utf-8") as f:
    f.write(svg_sq)

subprocess.run(["qlmanage", "-t", "-s", str(CONTENT_W), "-o", "/Users/xlisp/.gemini/antigravity-cli/brain/e8d309ec-554d-4c7e-b637-4440f2073590/scratch", tmp_svg], check=True)
im = Image.open(tmp_svg + ".png")
cropped = im.crop((0, 0, CONTENT_W, CONTENT_H))
out_png = "/Users/xlisp/PyPro/13.560MHz-light-switch/docs/02_完整系统电路原理图.png"
cropped.save(out_png)
print("Saved crisp PNG:", out_png, cropped.size)

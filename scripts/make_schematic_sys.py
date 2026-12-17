svg = '''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="2200" height="1450" viewBox="0 0 2200 1450">
  <defs>
    <style>
      .bg { fill: #0f172a; }
      .panel { fill: #162032; stroke: #334155; stroke-width: 2; rx: 12; }
      .subbox { fill: #111a2b; stroke-width: 1.8; stroke-dasharray: 8,5; rx: 8; }
      .title { font-family: "Hiragino Sans GB", "STHeiti", "PingFang SC", sans-serif; font-size: 30px; font-weight: bold; fill: #f8fafc; }
      .subtitle { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 16px; fill: #94a3b8; }
      .sec-title { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 20px; font-weight: bold; }
      .ic-box { fill: #1e293b; stroke-width: 2.4; rx: 6; }
      .ic-name { font-family: "Hiragino Sans GB", "STHeiti", monospace; font-size: 17px; font-weight: bold; fill: #f8fafc; text-anchor: middle; }
      .ic-sub { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 13px; fill: #94a3b8; text-anchor: middle; }
      .pin { font-family: "Menlo", "Monaco", monospace; font-size: 12.5px; fill: #cbd5e1; }
      .pin-r { font-family: "Menlo", "Monaco", monospace; font-size: 12.5px; fill: #cbd5e1; text-anchor: end; }
      .lbl { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 14px; fill: #e2e8f0; }
      .lbl-sm { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 12.5px; fill: #94a3b8; }
      .lbl-hi { font-family: "Hiragino Sans GB", "STHeiti", sans-serif; font-size: 14px; font-weight: bold; fill: #fda4af; }
      .wire { fill: none; stroke: #38bdf8; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
      .wire-pwr { fill: none; stroke: #ef4444; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
      .wire-gnd { fill: none; stroke: #64748b; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
      .wire-rf { fill: none; stroke: #a855f7; stroke-width: 2.4; stroke-linecap: round; stroke-linejoin: round; }
      .wire-mot { fill: none; stroke: #22c55e; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
      .wire-touch { fill: none; stroke: #f43f5e; stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
      .comp { fill: none; stroke: #e2e8f0; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
      .comp-fill { fill: #1e293b; stroke: #e2e8f0; stroke-width: 2; }
      .node { fill: #38bdf8; }
      .node-pwr { fill: #ef4444; }
      .node-gnd { fill: #64748b; }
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

  <!-- Background -->
  <rect class="bg" x="0" y="0" width="2200" height="1450"/>

  <!-- Header -->
  <rect x="0" y="0" width="2200" height="96" fill="#172033"/>
  <line x1="0" y1="96" x2="2200" y2="96" stroke="#38bdf8" stroke-width="3"/>
  <text x="40" y="45" class="title">433.92MHz 无线遥控机械开关 — 完整系统电路原理图（发射端 + 接收端）</text>
  <text x="40" y="76" class="subtitle">基于实拍主板 DCYK-V1（发射）与 HPDZ HWSP-V1（接收）逆向还原  |  红线=电源  灰线=地线  紫线=RF射频  红粉线=方案B触摸注入通道  绿线=马达驱动</text>

  <!-- ==================== TOP SECTION: TRANSMITTER ==================== -->
  <rect class="panel" x="36" y="120" width="2128" height="330"/>
  <text x="60" y="156" class="sec-title" fill="#4ade80">一、发射端电路原理图（PCB: DCYK-V1，单键 433.92MHz 发射遥控器）</text>

  <!-- Battery CR2032 -->
  <g transform="translate(110, 250)">
    <line class="wire-pwr" x1="0" y1="-40" x2="0" y2="0"/>
    <line stroke="#ef4444" stroke-width="4" x1="-26" y1="0" x2="26" y2="0"/>
    <line stroke="#94a3b8" stroke-width="2.5" x1="-14" y1="12" x2="14" y2="12"/>
    <line stroke="#ef4444" stroke-width="4" x1="-26" y1="24" x2="26" y2="24"/>
    <line stroke="#94a3b8" stroke-width="2.5" x1="-14" y1="36" x2="14" y2="36"/>
    <line class="wire-gnd" x1="0" y1="36" x2="0" y2="85"/>
    <!-- GND symbol -->
    <line class="wire-gnd" x1="-18" y1="85" x2="18" y2="85"/>
    <line class="wire-gnd" x1="-11" y1="92" x2="11" y2="92"/>
    <line class="wire-gnd" x1="-5" y1="99" x2="5" y2="99"/>
    <text x="-38" y="-8" class="lbl" fill="#f87171">+</text>
    <text x="-38" y="45" class="lbl" fill="#94a3b8">-</text>
    <text x="35" y="12" class="lbl">CR2032</text>
    <text x="35" y="32" class="lbl-sm">3V 纽扣电池</text>
  </g>

  <!-- Power rail to SW0 & TX IC -->
  <path class="wire-pwr" d="M 110 210 L 660 210 L 660 235"/>
  <circle class="node-pwr" cx="270" cy="210" r="4"/>
  <path class="wire-pwr" d="M 270 210 L 270 295 L 310 295"/>

  <!-- SW0 Tactile Switch -->
  <g transform="translate(310, 295)">
    <circle cx="0" cy="0" r="4" fill="#facc15"/>
    <circle cx="60" cy="0" r="4" fill="#facc15"/>
    <line stroke="#facc15" stroke-width="3" x1="4" y1="-2" x2="54" y2="-22"/>
    <line stroke="#facc15" stroke-width="2" x1="30" y1="-15" x2="30" y2="-32"/>
    <line stroke="#facc15" stroke-width="3" x1="16" y1="-32" x2="44" y2="-32"/>
    <text x="30" y="28" class="ic-sub" fill="#fde047">SW0 红色轻触按键</text>
    <text x="30" y="46" class="ic-sub">按下触发编码发射</text>
  </g>
  <path class="wire" d="M 370 295 L 550 295" marker-end="url(#arr-sky)"/>

  <!-- TX IC (SOP-8) -->
  <rect class="ic-box" x="555" y="220" width="270" height="175" stroke="#38bdf8"/>
  <text x="690" y="268" class="ic-name">433M 编码+发射二合一 IC</text>
  <text x="690" y="290" class="ic-sub">SOP-8（内置 EV1527 编码）</text>
  <text x="690" y="310" class="ic-sub">+ 32× PLL 锁相环 + ASK 功放</text>
  <text x="565" y="248" class="pin">VDD</text>
  <text x="565" y="300" class="pin">KEY_IN</text>
  <text x="565" y="365" class="pin">GND</text>
  <text x="815" y="255" class="pin-r">RF_OUT</text>
  <text x="815" y="315" class="pin-r">XIN / XOUT</text>
  <text x="815" y="365" class="pin-r">LED_DRV</text>

  <!-- TX IC GND -->
  <path class="wire-gnd" d="M 555 360 L 490 360 L 490 390"/>
  <line class="wire-gnd" x1="474" y1="390" x2="506" y2="390"/>
  <line class="wire-gnd" x1="481" y1="397" x2="499" y2="397"/>

  <!-- Crystal Y1 13.560MHz -->
  <path class="wire" d="M 825 310 L 905 310"/>
  <g transform="translate(905, 290)">
    <rect x="14" y="0" width="12" height="40" fill="none" stroke="#c084fc" stroke-width="2.4"/>
    <line stroke="#c084fc" stroke-width="2.4" x1="6" y1="4" x2="6" y2="36"/>
    <line stroke="#c084fc" stroke-width="2.4" x1="34" y1="4" x2="34" y2="36"/>
    <line class="wire" x1="0" y1="20" x2="6" y2="20"/>
    <line class="wire-gnd" x1="34" y1="20" x2="55" y2="20"/>
    <line class="wire-gnd" x1="55" y1="20" x2="55" y2="48"/>
    <line class="wire-gnd" x1="42" y1="48" x2="68" y2="48"/>
    <line class="wire-gnd" x1="48" y1="54" x2="62" y2="54"/>
    <text x="20" y="-10" class="ic-sub" fill="#d8b4fe">Y1: 13.560MHz</text>
    <text x="115" y="18" class="lbl-sm" fill="#c084fc">×32 倍频 = 433.92MHz</text>
  </g>

  <!-- TX LED + R1 -->
  <path class="wire" d="M 825 360 L 895 360"/>
  <rect class="comp-fill" x="895" y="349" width="56" height="22"/>
  <text x="923" y="388" class="ic-sub">R1 (2kΩ)</text>
  <line class="wire" x1="951" y1="360" x2="995" y2="360"/>
  <!-- LED symbol -->
  <polygon points="995,348 995,372 1018,360" fill="#4ade80" stroke="#4ade80" stroke-width="2"/>
  <line stroke="#4ade80" stroke-width="2.5" x1="1018" y1="348" x2="1018" y2="372"/>
  <text x="1008" y="392" class="ic-sub" fill="#4ade80">发射 LED</text>
  <path class="wire-gnd" d="M 1018 360 L 1055 360 L 1055 390"/>
  <line class="wire-gnd" x1="1042" y1="390" x2="1068" y2="390"/>
  <line class="wire-gnd" x1="1048" y1="397" x2="1062" y2="397"/>

  <!-- RF Matching Network L1/L2/C4 -> PCB Antenna -->
  <path class="wire-rf" d="M 825 250 L 920 250"/>
  <!-- L1 inductor -->
  <path class="wire-rf" d="M 920 250 q 8 -14 16 0 q 8 -14 16 0 q 8 -14 16 0 q 8 -14 16 0"/>
  <text x="952" y="230" class="ic-sub" fill="#c084fc">L1</text>
  <line class="wire-rf" x1="984" y1="250" x2="1055" y2="250"/>
  <!-- C4 shunt cap to GND -->
  <circle fill="#a855f7" cx="1020" cy="250" r="3.5"/>
  <line class="wire-rf" x1="1020" y1="250" x2="1020" y2="275"/>
  <line stroke="#c084fc" stroke-width="2.5" x1="1007" y1="275" x2="1033" y2="275"/>
  <line stroke="#c084fc" stroke-width="2.5" x1="1007" y1="284" x2="1033" y2="284"/>
  <line class="wire-gnd" x1="1020" y1="284" x2="1020" y2="305"/>
  <line class="wire-gnd" x1="1008" y1="305" x2="1032" y2="305"/>
  <text x="1048" y="286" class="lbl-sm">C4 (7pF)</text>

  <!-- L2 inductor -->
  <path class="wire-rf" d="M 1055 250 q 8 -14 16 0 q 8 -14 16 0 q 8 -14 16 0 q 8 -14 16 0"/>
  <text x="1087" y="230" class="ic-sub" fill="#c084fc">L2 (24nH)</text>
  <line class="wire-rf" x1="1119" y1="250" x2="1220" y2="250"/>

  <!-- TX Antenna symbol -->
  <g transform="translate(1220, 250)">
    <line class="wire-rf" x1="0" y1="0" x2="0" y2="-45"/>
    <line class="wire-rf" x1="-18" y1="-65" x2="0" y2="-40"/>
    <line class="wire-rf" x1="18" y1="-65" x2="0" y2="-40"/>
    <line class="wire-rf" x1="0" y1="-65" x2="0" y2="-40"/>
    <text x="26" y="-42" class="lbl" fill="#d8b4fe">PCB 蛇形发射天线</text>
  </g>

  <!-- Wireless RF Wave Link Box -->
  <rect x="1420" y="185" width="705" height="220" rx="12" fill="#1e1b4b" stroke="#8b5cf6" stroke-width="2" stroke-dasharray="10,6"/>
  <text x="1772" y="232" class="sec-title" fill="#c4b5fd" text-anchor="middle">433.92MHz ASK/OOK 无线射频通道</text>
  <path fill="none" stroke="#a855f7" stroke-width="3" d="M 1480 285 q 22 -30 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0 t 44 0"/>
  <text x="1772" y="335" class="lbl" text-anchor="middle" fill="#e9d5ff">调制方式：幅移键控 (ASK/OOK) 固定编码脉冲</text>
  <text x="1772" y="365" class="lbl-sm" text-anchor="middle" fill="#fda4af">★ 采用【方案 B】改装后：直接由本地定时器从接收端触摸通道注入，不再依赖本发射端</text>

  <!-- ==================== BOTTOM SECTION: RECEIVER ==================== -->
  <rect class="panel" x="36" y="485" width="2128" height="925"/>
  <text x="60" y="522" class="sec-title" fill="#38bdf8">二、接收端（马达端）完整电路原理图（PCB: HPDZ HWSP-V1，含充电/保护/射频/触摸/马达驱动）</text>

  <!-- Dashed Block 1: RF Receiver -->
  <rect class="subbox" x="62" y="550" width="665" height="315" stroke="#8b5cf6"/>
  <text x="80" y="578" class="lbl" fill="#c4b5fd">① 433.92MHz 超外差无线接收模块</text>

  <!-- RX Antenna -->
  <g transform="translate(110, 680)">
    <line class="wire-rf" x1="0" y1="0" x2="0" y2="-45"/>
    <line class="wire-rf" x1="-16" y1="-62" x2="0" y2="-38"/>
    <line class="wire-rf" x1="16" y1="-62" x2="0" y2="-38"/>
    <line class="wire-rf" x1="0" y1="-62" x2="0" y2="-38"/>
    <text x="-28" y="25" class="lbl-sm" fill="#c4b5fd">PCB 蛇形</text>
    <text x="-28" y="43" class="lbl-sm" fill="#c4b5fd">接收天线</text>
  </g>
  <line class="wire-rf" x1="110" y1="680" x2="165" y2="680"/>
  <!-- RX LC Matching box -->
  <rect x="165" y="655" width="95" height="50" rx="6" fill="#1e293b" stroke="#a855f7" stroke-width="2"/>
  <text x="212" y="677" class="ic-sub" fill="#d8b4fe">LC 匹配</text>
  <text x="212" y="695" class="ic-sub">滤波网络</text>
  <line class="wire-rf" x1="260" y1="680" x2="318" y2="680" marker-end="url(#arr-purp)"/>

  <!-- 012 Superhet RX IC -->
  <rect class="ic-box" x="322" y="605" width="230" height="175" stroke="#38bdf8"/>
  <text x="437" y="652" class="ic-name">012 超外差接收 IC</text>
  <text x="437" y="674" class="ic-sub">SOP-8 (2423JCM281)</text>
  <text x="437" y="694" class="ic-sub">SYN480R 兼容架构</text>
  <text x="437" y="714" class="ic-sub">本振 432.68MHz / IF 1.24MHz</text>
  <text x="332" y="685" class="pin">ANT</text>
  <text x="332" y="635" class="pin">VDD</text>
  <text x="332" y="758" class="pin">GND</text>
  <text x="542" y="660" class="pin-r">DATA_OUT</text>
  <text x="542" y="740" class="pin-r">XTAL</text>

  <!-- 13.52127MHz Crystal -->
  <line class="wire" x1="552" y1="735" x2="600" y2="735"/>
  <g transform="translate(600, 715)">
    <rect x="12" y="0" width="12" height="40" fill="none" stroke="#c084fc" stroke-width="2.4"/>
    <line stroke="#c084fc" stroke-width="2.4" x1="5" y1="4" x2="5" y2="36"/>
    <line stroke="#c084fc" stroke-width="2.4" x1="31" y1="4" x2="31" y2="36"/>
    <line class="wire" x1="0" y1="20" x2="5" y2="20"/>
    <line class="wire-gnd" x1="31" y1="20" x2="50" y2="20"/>
    <line class="wire-gnd" x1="50" y1="20" x2="50" y2="48"/>
    <line class="wire-gnd" x1="38" y1="48" x2="62" y2="48"/>
    <text x="18" y="66" class="ic-sub" fill="#d8b4fe">13.52127MHz</text>
    <text x="18" y="84" class="ic-sub">接收专用晶振</text>
  </g>
  <!-- 012 power & gnd -->
  <path class="wire-pwr" d="M 322 630 L 290 630 L 290 595"/>
  <text x="268" y="590" class="lbl-sm" fill="#f87171">VBAT/VCC</text>
  <path class="wire-gnd" d="M 322 753 L 290 753 L 290 795"/>
  <line class="wire-gnd" x1="275" y1="795" x2="305" y2="795"/>
  <line class="wire-gnd" x1="281" y1="802" x2="299" y2="802"/>

  <!-- Dashed Block 2: Touch Sensor (PLAN B INJECTION!) -->
  <rect class="subbox" x="62" y="895" width="665" height="245" stroke="#f43f5e"/>
  <text x="80" y="924" class="lbl-hi">② 本地电容触摸模块（★ 方案 B 核心改装切入点）</text>

  <!-- Touch Spring -->
  <g transform="translate(108, 1020)">
    <circle cx="0" cy="0" r="26" fill="none" stroke="#fb923c" stroke-width="2.5"/>
    <circle cx="0" cy="0" r="16" fill="none" stroke="#fb923c" stroke-width="2"/>
    <circle cx="0" cy="0" r="7" fill="none" stroke="#fb923c" stroke-width="1.8"/>
    <text x="0" y="48" class="ic-sub" fill="#fdba74">触摸弹簧</text>
    <text x="0" y="66" class="ic-sub" fill="#fda4af">(方案B拆除)</text>
  </g>
  <line class="wire-touch" x1="134" y1="1020" x2="185" y2="1020"/>
  <rect class="comp-fill" x="185" y="1009" width="58" height="22"/>
  <text x="214" y="1048" class="ic-sub">202 (2kΩ)</text>
  <line class="wire-touch" x1="243" y1="1020" x2="318" y2="1020"/>

  <!-- PT2041AT IC -->
  <rect class="ic-box" x="322" y="950" width="245" height="165" stroke="#f43f5e"/>
  <text x="444" y="995" class="ic-name" fill="#ffe4e6">PT2041AT (UF)</text>
  <text x="444" y="1016" class="ic-sub">SOT23-6 电容触摸 IC</text>
  <text x="444" y="1036" class="ic-sub">2.4V~5.5V / 2µA 待机</text>
  <text x="332" y="1025" class="pin">3: TCH</text>
  <text x="332" y="982" class="pin">5: VDD</text>
  <text x="332" y="1085" class="pin">2: VSS</text>
  <text x="557" y="1005" class="pin-r" fill="#fda4af">1: QC (输出)</text>
  <text x="557" y="1065" class="pin-r">4: AHLB / 6: TOG</text>
  <text x="557" y="1085" class="ic-sub" text-anchor="end">(悬空/内部下拉)</text>

  <!-- PT2041AT VDD & GND -->
  <path class="wire-pwr" d="M 322 977 L 285 977 L 285 952"/>
  <text x="262" y="947" class="lbl-sm" fill="#f87171">VCC</text>
  <path class="wire-gnd" d="M 322 1080 L 285 1080 L 285 1110"/>
  <line class="wire-gnd" x1="270" y1="1110" x2="300" y2="1110"/>

  <!-- ER1 IR Reserved note -->
  <rect x="62" y="1165" width="665" height="72" rx="8" fill="#111a2b" stroke="#475569" stroke-width="1.5" stroke-dasharray="6,4"/>
  <text x="82" y="1195" class="lbl" fill="#94a3b8">③ 预留红外接收焊盘 ER1（当前空焊）：V = 系统电源 VCC  |  D = 红外数据输入  |  S = 地线 GND</text>
  <text x="82" y="1220" class="lbl-sm">提示：ER1 的 V 与 S 焊盘面积较大，适合方案 B 用万用表测量电压或作为辅助取电/接地测试点（焊前需实测通断）。</text>

  <!-- ==================== CENTER: MAIN MCU ==================== -->
  <rect class="subbox" x="780" y="550" width="480" height="590" stroke="#22d3ee"/>
  <text x="802" y="578" class="lbl" fill="#67e8f9">④ 核心控制单元（原厂逻辑完全复用）</text>

  <!-- Data wires into MCU -->
  <path class="wire" d="M 552 655 L 875 655" marker-end="url(#arr-sky)"/>
  <text x="645" y="644" class="lbl-sm" fill="#7dd3fc">433M 解调码流</text>

  <path class="wire-touch" d="M 567 1000 L 755 1000 L 755 770 L 875 770" marker-end="url(#arr-rose)"/>
  <!-- Cut mark for Plan B -->
  <g transform="translate(670, 1000)">
    <rect x="-58" y="-36" width="116" height="24" rx="4" fill="#881337" stroke="#f43f5e"/>
    <text x="0" y="-19" class="ic-sub" fill="#ffe4e6">方案B 信号注入点</text>
    <circle cx="0" cy="0" r="6" fill="#f43f5e" stroke="#ffffff" stroke-width="2"/>
  </g>

  <!-- Unmarked SOP-8 MCU -->
  <rect class="ic-box" x="880" y="610" width="320" height="285" stroke="#22d3ee"/>
  <text x="1040" y="685" class="ic-name" fill="#67e8f9">无丝印主控单片机 MCU</text>
  <text x="1040" y="710" class="ic-sub">SOP-8 低功耗 8 位 MCU</text>
  <text x="1040" y="742" class="ic-sub">• 解码 433M 遥控信号 / 配对学习</text>
  <text x="1040" y="766" class="ic-sub">• 响应触摸脉冲触发动作</text>
  <text x="1040" y="790" class="ic-sub">• 自动控制马达正转按压 + 反转复位</text>
  <text x="1040" y="814" class="ic-sub">• 含防堵转定时保护与低功耗休眠</text>

  <text x="892" y="660" class="pin">RF_DATA</text>
  <text x="892" y="775" class="pin" fill="#fda4af">TOUCH_IN</text>
  <text x="892" y="855" class="pin">VDD / GND</text>
  <text x="1188" y="685" class="pin-r" fill="#86efac">MOT_IN1</text>
  <text x="1188" y="745" class="pin-r" fill="#86efac">MOT_IN2</text>
  <text x="1188" y="845" class="pin-r">LED_OUT</text>

  <!-- Blue Status LED -->
  <path class="wire" d="M 1200 840 L 1228 840 L 1228 970 L 1140 970"/>
  <rect class="comp-fill" x="1082" y="959" width="58" height="22"/>
  <text x="1111" y="998" class="ic-sub">202 (2kΩ)</text>
  <line class="wire" x1="1082" y1="970" x2="1038" y2="970"/>
  <polygon points="1038,958 1038,982 1015,970" fill="#38bdf8" stroke="#38bdf8" stroke-width="2"/>
  <line stroke="#38bdf8" stroke-width="2.5" x1="1015" y1="958" x2="1015" y2="982"/>
  <text x="1026" y="1002" class="ic-sub" fill="#38bdf8">工作蓝灯</text>
  <path class="wire-gnd" d="M 1015 970 L 975 970 L 975 1005"/>
  <line class="wire-gnd" x1="960" y1="1005" x2="990" y2="1005"/>
  <line class="wire-gnd" x1="966" y1="1012" x2="984" y2="1012"/>

  <!-- Power & GND to MCU -->
  <path class="wire-pwr" d="M 880 850 L 835 850 L 835 1275"/>
  <circle class="node-pwr" cx="835" cy="1275" r="4.5"/>

  <!-- ==================== RIGHT: MOTOR DRIVER + MOTOR ==================== -->
  <rect class="subbox" x="1315" y="550" width="820" height="590" stroke="#22c55e"/>
  <text x="1338" y="578" class="lbl" fill="#86efac">⑤ H 桥电机驱动与机械执行机构</text>

  <!-- IN1 / IN2 lines from MCU to FM116C -->
  <path class="wire-mot" d="M 1200 680 L 1380 680" marker-end="url(#arr-grn)"/>
  <path class="wire-mot" d="M 1200 740 L 1380 740" marker-end="url(#arr-grn)"/>

  <!-- FM116C H-Bridge IC -->
  <rect class="ic-box" x="1385" y="615" width="265" height="215" stroke="#22c55e"/>
  <text x="1517" y="665" class="ic-name" fill="#86efac">FM116C 电机驱动</text>
  <text x="1517" y="688" class="ic-sub">SOT23-6 单通道 H 桥</text>
  <text x="1517" y="710" class="ic-sub">2.5V~5.0V / 500~600mA</text>
  <text x="1517" y="732" class="ic-sub">支持正转 / 反转 / 刹车 / 待机</text>
  <text x="1396" y="685" class="pin">2: IN1</text>
  <text x="1396" y="745" class="pin">3: IN2</text>
  <text x="1396" y="795" class="pin">5: VDD / 4: GND</text>
  <text x="1638" y="675" class="pin-r" fill="#86efac">6: OUT1</text>
  <text x="1638" y="755" class="pin-r" fill="#86efac">1: OUT2</text>

  <!-- Motor suppression caps + Motor -->
  <path class="wire-mot" d="M 1650 670 L 1845 670 L 1845 695"/>
  <path class="wire-mot" d="M 1650 750 L 1845 750 L 1845 725"/>

  <!-- Suppression capacitor between OUT1 and OUT2 -->
  <circle fill="#22c55e" cx="1740" cy="670" r="3.5"/>
  <circle fill="#22c55e" cx="1740" cy="750" r="3.5"/>
  <line class="wire-mot" x1="1740" y1="670" x2="1740" y2="704"/>
  <line stroke="#86efac" stroke-width="2.5" x1="1725" y1="704" x2="1755" y2="704"/>
  <line stroke="#86efac" stroke-width="2.5" x1="1725" y1="714" x2="1755" y2="714"/>
  <line class="wire-mot" x1="1740" y1="714" x2="1740" y2="750"/>
  <text x="1740" y="655" class="ic-sub">抗火花滤波电容</text>

  <!-- DC Motor Circle -->
  <g transform="translate(1920, 710)">
    <line class="wire-mot" x1="-75" y1="-15" x2="-46" y2="-15"/>
    <line class="wire-mot" x1="-75" y1="15" x2="-46" y2="15"/>
    <circle cx="0" cy="0" r="48" fill="#14532d" stroke="#4ade80" stroke-width="3"/>
    <text x="0" y="10" font-family="Menlo, sans-serif" font-size="34" font-weight="bold" fill="#dcfce7" text-anchor="middle">M</text>
    <text x="0" y="74" class="lbl" text-anchor="middle" fill="#86efac">微型直流减速马达</text>
    <text x="0" y="96" class="lbl-sm" text-anchor="middle">（位于主板背面，驱动机械拨臂按压按键）</text>
  </g>

  <!-- FM116C Truth Table -->
  <rect x="1355" y="885" width="740" height="220" rx="8" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>
  <text x="1378" y="916" class="lbl" fill="#86efac">FM116C 真值表 &amp; 原厂马达保护逻辑：</text>
  <text x="1378" y="948" class="pin">• IN1=0, IN2=0  →  高阻待机 (Standby，静态电流 &lt; 1µA)</text>
  <text x="1378" y="976" class="pin">• IN1=1, IN2=0  →  马达正转（机械臂下压电脑按键）</text>
  <text x="1378" y="1004" class="pin">• IN1=0, IN2=1  →  马达反转（机械臂抬起复位）</text>
  <text x="1378" y="1032" class="pin">• IN1=1, IN2=1  →  主动刹车 (Active Brake，快速停转)</text>
  <text x="1378" y="1072" class="lbl-sm" fill="#fde047">★ 为什么方案 B 不直接拆掉原厂 MCU？因为原厂 MCU 已调校好正反转精确时长与堵转保护，</text>
  <text x="1378" y="1093" class="lbl-sm" fill="#fde047">   从 PT2041AT 注入脉冲即可免费白嫖这套完整的机械动作控制，完全不用担心烧马达！</text>

  <!-- ==================== BOTTOM: POWER / CHARGER / PROTECTION ==================== -->
  <rect class="subbox" x="780" y="1165" width="1355" height="225" stroke="#eab308"/>
  <text x="802" y="1194" class="lbl" fill="#fde047">⑥ USB 充电管理与单节锂电池供电系统（方案 B 定时模块直接从此取电）</text>

  <!-- USB 5V Input -->
  <rect x="810" y="1240" width="120" height="82" rx="6" fill="#1e293b" stroke="#facc15" stroke-width="2"/>
  <text x="870" y="1274" class="ic-name" fill="#fde047">USB 5V</text>
  <text x="870" y="1296" class="ic-sub">充电接口</text>
  <text x="870" y="1313" class="ic-sub">(底部4脚)</text>

  <line class="wire-pwr" x1="930" y1="1275" x2="1015" y2="1275"/>
  <text x="972" y="1265" class="ic-sub" fill="#f87171">5V_IN</text>

  <!-- 57CL Charger IC -->
  <rect class="ic-box" x="1020" y="1222" width="230" height="120" stroke="#facc15"/>
  <text x="1135" y="1260" class="ic-name" fill="#fde047">57CL 锂电充电 IC</text>
  <text x="1135" y="1282" class="ic-sub">SOT23-6 (5057/TP4057)</text>
  <text x="1135" y="1303" class="ic-sub">4.2V 恒流/恒压线性充电</text>
  <text x="1135" y="1325" class="ic-sub">驱动红灯(充电) / 蓝灯(充满)</text>

  <line class="wire-pwr" x1="1250" y1="1275" x2="1355" y2="1275"/>
  <text x="1302" y="1265" class="ic-sub" fill="#f87171">BAT+ (3.0~4.2V)</text>

  <!-- Li-ion Battery -->
  <rect x="1360" y="1235" width="165" height="92" rx="8" fill="#1c1917" stroke="#fb923c" stroke-width="2.4"/>
  <text x="1442" y="1272" class="ic-name" fill="#fdba74">3.7V 锂电池</text>
  <text x="1442" y="1295" class="ic-sub">单节软包锂电</text>
  <text x="1442" y="1315" class="ic-sub">满电 4.2V / 放完 3.0V</text>

  <!-- R302b Protection IC -->
  <line class="wire-pwr" x1="1525" y1="1265" x2="1605" y2="1265"/>
  <line class="wire-gnd" x1="1525" y1="1305" x2="1605" y2="1305"/>
  <rect class="ic-box" x="1610" y="1222" width="250" height="120" stroke="#fbbf24"/>
  <text x="1735" y="1260" class="ic-name" fill="#fcd34d">R302b 锂电保护 IC</text>
  <text x="1735" y="1282" class="ic-sub">SOT23-5 二合一 (内置 MOS)</text>
  <text x="1735" y="1303" class="ic-sub">+ 101 (100Ω) 采样电阻</text>
  <text x="1735" y="1325" class="ic-sub">过充 / 过放 / 过流 / 短路保护</text>

  <!-- Regulated/Protected System Rail Output -->
  <path class="wire-pwr" d="M 1860 1265 L 2080 1265"/>
  <path class="wire-gnd" d="M 1860 1305 L 2080 1305"/>
  <rect x="1900" y="1228" width="215" height="110" rx="8" fill="#450a0a" stroke="#ef4444" stroke-width="2"/>
  <text x="2007" y="1256" class="ic-name" fill="#fecaca">系统供电总线</text>
  <text x="2007" y="1280" class="ic-sub" fill="#fca5a5">VBAT_SYS (3.0~4.2V)</text>
  <text x="2007" y="1302" class="ic-sub" fill="#cbd5e1">与系统地 GND_SYS</text>
  <text x="2007" y="1324" class="ic-sub" fill="#fde047">★ 供全板 + 方案B定时器</text>
</svg>
'''

with open("/Users/xlisp/PyPro/13.560MHz-light-switch/docs/02_完整系统电路原理图.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("Wrote SVG!")

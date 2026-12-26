---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/practical-design/high-side-driving-and-isolation.zh-CN.md
concept: high-side-driving-and-isolation
covers: []
domain: power-electronics
en_url: /academy/power-electronics/high-side-driving-and-isolation/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/gate_drive_high_side.py
labs:
- labs/power-electronics/gate_drive_high_side.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.gate-driving
next_links:
- title: 死区、米勒误导通与保护
  url: /academy/power-electronics/dead-time-miller-turn-on-and-protection-zh/
permalink: /academy/power-electronics/high-side-driving-and-isolation-zh/
prerequisite_links:
- title: 栅极驱动必须做到什么
  url: /academy/power-electronics/gate-drive-requirements-zh/
render_with_liquid: false
source_path: curriculum/power-electronics/practical-design/high-side-driving-and-isolation.zh-CN.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 7e475f3cf151a7937e235d26f9f702f36afed452f735bf2957f0814d965097a5
title: 上管驱动、自举与隔离
track: practical-design
translation_status: machine-translation
translations:
  en: /academy/power-electronics/high-side-driving-and-isolation/
  zh: /academy/power-electronics/high-side-driving-and-isolation-zh/
zh_url: /academy/power-electronics/high-side-driving-and-isolation-zh/
---

<p class="academy-lesson-position">第 2 课（共 3 课）· 栅极驱动与保护</p>

桥臂上管的源极接在开关节点上，而这个节点在两条母线之间来回跳变。上管的驱动器必须跟着它一起跳。本课给出实现这一点的两种办法及其参数，并说明各自适用的场合。

## 学完能做什么

- 解释上管驱动器为什么需要浮动电源。
- 确定自举电容的大小，并找出它对占空比和导通时间的限制。
- 在自举与隔离电源之间做出选择，并给出隔离所需的共模抗扰度。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d5-floating-reference.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d5-floating-reference.zh-CN.svg" alt="两条矩形波形：开关节点在 0 V 与 800 V 之间跳变，而以该节点为参考的上管栅极电压只在 −4 V 与 +18 V 之间变化" loading="lazy"></picture></figure>

*图 1　开关节点的电压，以及以它为参考的上管栅极电压。*

## 会移动的参考点

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d5-bootstrap-circuit.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d5-bootstrap-circuit.zh-CN.svg" alt="带自举电源的一个桥臂：下管侧电源经电阻和二极管给电容充电，电容接在上管驱动器的电源引脚与开关节点之间" loading="lazy"></picture></figure>

*图 2　上管驱动器的自举电源。*

栅极电压总是相对器件自己的源极来衡量。对下管，源极就是负母线，控制器也在这个电位上。对上管，源极是开关节点 $$v_{sw}$$。

因此上管驱动器的电源和输入信号都必须浮在 $$v_{sw}$$ 上。最简单的浮动电源是一个电容，如图 2 所示。

## 自举：下管导通时补充电荷

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;d5-bootstrap-voltage&quot;,&quot;id&quot;:&quot;on-share&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;上管导通时间占周期的比例&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;d5-bootstrap-voltage.f01&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;上管在每个周期的 20 % 内导通：电容补充电荷的时间为 79.6 μs，即 23.4 个时间常数。三个周期内自举电压最低降到 17.07 V，第三次补充之后为 17.20 V。&quot;,&quot;readouts&quot;:[[&quot;补充电荷的时间&quot;,&quot;79.6 μs&quot;],[&quot;最低电压&quot;,&quot;17.07 V&quot;],[&quot;第三次补充之后&quot;,&quot;17.20 V&quot;]]},{&quot;frame&quot;:&quot;d5-bootstrap-voltage.f02&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;上管在每个周期的 40 % 内导通：电容补充电荷的时间为 59.7 μs，即 17.6 个时间常数。三个周期内自举电压最低降到 17.04 V，第三次补充之后为 17.20 V。&quot;,&quot;readouts&quot;:[[&quot;补充电荷的时间&quot;,&quot;59.7 μs&quot;],[&quot;最低电压&quot;,&quot;17.04 V&quot;],[&quot;第三次补充之后&quot;,&quot;17.20 V&quot;]]},{&quot;frame&quot;:&quot;d5-bootstrap-voltage.f03&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;上管在每个周期的 60 % 内导通：电容补充电荷的时间为 39.8 μs，即 11.7 个时间常数。三个周期内自举电压最低降到 17.01 V，第三次补充之后为 17.20 V。&quot;,&quot;readouts&quot;:[[&quot;补充电荷的时间&quot;,&quot;39.8 μs&quot;],[&quot;最低电压&quot;,&quot;17.01 V&quot;],[&quot;第三次补充之后&quot;,&quot;17.20 V&quot;]]},{&quot;frame&quot;:&quot;d5-bootstrap-voltage.f04&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;上管在每个周期的 80 % 内导通：电容补充电荷的时间为 19.9 μs，即 5.9 个时间常数。三个周期内自举电压最低降到 16.98 V，第三次补充之后为 17.20 V。&quot;,&quot;readouts&quot;:[[&quot;补充电荷的时间&quot;,&quot;19.9 μs&quot;],[&quot;最低电压&quot;,&quot;16.98 V&quot;],[&quot;第三次补充之后&quot;,&quot;17.20 V&quot;]]},{&quot;frame&quot;:&quot;d5-bootstrap-voltage&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;上管在每个周期的 90 % 内导通：电容补充电荷的时间为 10.2 μs，即 3.0 个时间常数。三个周期内自举电压最低降到 16.96 V，第三次补充之后为 17.19 V。&quot;,&quot;readouts&quot;:[[&quot;补充电荷的时间&quot;,&quot;10.2 μs&quot;],[&quot;最低电压&quot;,&quot;16.96 V&quot;],[&quot;第三次补充之后&quot;,&quot;17.19 V&quot;]]},{&quot;frame&quot;:&quot;d5-bootstrap-voltage.f06&quot;,&quot;value&quot;:&quot;95 %&quot;,&quot;alt&quot;:&quot;上管在每个周期的 95 % 内导通：电容补充电荷的时间为 5.0 μs，即 1.5 个时间常数。三个周期内自举电压最低降到 16.89 V，第三次补充之后为 17.13 V。&quot;,&quot;readouts&quot;:[[&quot;补充电荷的时间&quot;,&quot;5.0 μs&quot;],[&quot;最低电压&quot;,&quot;16.89 V&quot;],[&quot;第三次补充之后&quot;,&quot;17.13 V&quot;]]},{&quot;frame&quot;:&quot;d5-bootstrap-voltage.f07&quot;,&quot;value&quot;:&quot;98 %&quot;,&quot;alt&quot;:&quot;上管在每个周期的 98 % 内导通：电容补充电荷的时间为 2.0 μs，即 0.6 个时间常数。三个周期内自举电压最低降到 16.75 V，第三次补充之后为 16.95 V。&quot;,&quot;readouts&quot;:[[&quot;补充电荷的时间&quot;,&quot;2.0 μs&quot;],[&quot;最低电压&quot;,&quot;16.75 V&quot;],[&quot;第三次补充之后&quot;,&quot;16.95 V&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d5-bootstrap-voltage.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d5-bootstrap-voltage.zh-CN.svg" alt="三个开关周期内的自举电压：每次开通时下跳一步，上管导通期间缓慢下降，下管导通时得到补充" loading="lazy"></picture></figure>

*图 3　上管在每个周期的大部分时间导通时的自举电压。在 AIPE 网站上可以改变上管的导通时间。*

下管导通时，开关节点位于负母线，下管侧电源 $$V_{CC}$$ 经二极管给自举电容充电。节点跳到高电位后，二极管截止，上管驱动器只靠这个电容供电。

在下一次补充之前，它要提供栅极电荷，还要在导通时间 $$t_{on}$$ 内提供驱动器自身的静态电流 $$I_q$$。若允许它的电压下降 $$\Delta V$$：

$$
C_{boot} \ge \frac{Q_G + I_q\,t_{on}}{\Delta V}
$$

电容补充电荷也需要时间，大约是自举电阻与 $$C_{boot}$$ 时间常数的几倍。下管至少要导通这么长时间，这就限制了上管的占空比。

## 自举的尽头

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d5-capacitance-vs-on-time.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d5-capacitance-vs-on-time.zh-CN.svg" alt="对数坐标上最小自举电容随不补充电荷的导通时间的变化：一个开关周期需 0.34 μF，3.3 ms 需 6.8 μF，20 ms 需 40 μF" loading="lazy"></picture></figure>

*图 4　最小自举电容随不补充电荷的时间的变化。*

只要下管有规律地导通，自举就能工作。上管无限期导通时它就失效了：占空比 100 % 时，或者传动系统在零速下让某一个开关一直导通时。如果上管连续导通的时间是确定的，例如逆变器桥臂在输出周期的一部分时间里一直接在一条母线上，电容就要随这段时间加大。

它也只能提供一个电压。需要负关断电压的栅极，靠一个二极管和一个电容是不够的。

在低压、普通 PWM 的场合，自举是最便宜的方案，也是通常的做法。

## 隔离电源

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d5-isolated-circuit.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d5-isolated-circuit.zh-CN.svg" alt="方框图：控制器和隔离电源的原边处于控制电位，电源副边和驱动器位于开关节点一侧，中间是隔离栅，隔离栅上有寄生电容" loading="lazy"></picture></figure>

*图 5　隔离驱动器与隔离电源。*

通用的办法是给上管驱动器配一个专用的小型隔离电源，输出一正一负两个电压，并让栅极信号跨过隔离栅传送。这样导通时间和占空比都不受限制。

这个电源要提供上一课求出的驱动功率，再加上驱动器的静态功耗。每个开关只需要零点几瓦。

## 什么跨过了隔离栅

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/devices-and-gate-driving/d5-common-mode-current.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/devices-and-gate-driving/d5-common-mode-current.zh-CN.svg" alt="隔离电容为 2 pF 和 10 pF 时，流过它的电流随开关节点电压变化率的变化，并标出算例中的变化率" loading="lazy"></picture></figure>

*图 6　流过隔离电容的共模电流。*

隔离并不完美：信号隔离器和电源变压器都有一个跨接在隔离栅两端的小电容 $$C_{iso}$$。开关节点每跳变一次，就有电流流过它；这个电流在跨过隔离栅的所有导线中同向流动，所以叫共模电流：

$$
i_{cm} = C_{iso}\,\frac{\mathrm{d}v_{sw}}{\mathrm{d}t}
$$

这个电流流入控制侧，可能破坏栅极信号。因此隔离器会标明共模瞬态抗扰度，即它还能正确传递信号的最大变化率。它必须高于开关节点最陡处的变化率并留有裕量，而最陡处比 10 % 到 90 % 的平均值更高。

## 算例

半桥桥臂的上管，使用代表性 MOSFET。电源、驱动器和隔离栅的各项参数均为**假设值**，取常见量级。

1. 开关节点：电位摆动整个母线电压，电路模型中边沿最陡处达到 40.2 V/ns。
2. 自举电压：经二极管后为 17.2 V。
3. 普通 PWM：一个周期 99.5 μs 内，电容要提供栅极电荷和驱动器 1 mA 的静态电流，合计 167.5 nC。若最多允许下降 0.5 V，需要 0.335 μF；本设计取 0.68 μF。
4. 补充电荷需要 10.2 μs，所以上管最多能在 89.7 % 的周期内导通。
5. 逆变器桥臂的某些驱动方式在输出 50 Hz 时要让上管连续导通 3.33 ms。这时最小电容为 6.80 μF。
6. 隔离栅：40.2 V/ns 下，10 pF 的耦合电容流过 0.402 A。留出裕量，隔离需要约 80 V/ns 的抗扰度。

这个器件关断时需要负栅压，一个自举电容不够，因此本设计采用隔离电源和隔离驱动器。以上是模型计算结果和假设的元件参数，不是测量值。

## 动手试试

```sh
python labs/power-electronics/gate_drive_high_side.py
python labs/power-electronics/gate_drive_high_side.py --clamp-time 0.02
python labs/power-electronics/gate_drive_high_side.py --f-sw 50000
```

脚本只需要 Python。先预测：50 kHz 时，最小自举电容是变大还是变小？

## 自测

1. 上管驱动器为什么不能直接用下管驱动器的电源供电？
2. $$Q_G$$ = 50 nC，$$I_q$$ = 0.5 mA，导通时间 200 μs，允许下降 0.3 V。求最小自举电容。
3. 某桥臂必须以 100 % 占空比运行数秒。这对自举电源意味着什么？
4. 隔离电容 5 pF，变化率 50 V/ns：流过隔离栅的电流是多少？
5. 为什么开关速度高对栅极驱动的隔离是一种负担？

<details markdown="1"><summary>答案</summary>

1. 它的参考点是开关节点，上管导通时该节点位于正母线。以负母线为参考的电源，这时比需要的位置低几百伏。
2. 电荷 50 nC + 0.5 mA × 200 μs = 150 nC，150 nC/0.3 V = 0.5 μF。
3. 行不通：电容始终得不到补充，电压降到欠压阈值后，驱动器进入欠压锁定并封锁输出。需要隔离电源，或者用电荷泵持续给电容补充电荷。
4. 5 pF × 50 V/ns = 0.25 A。
5. 共模电流与变化率成正比，而隔离器只能在其额定变化率以内正确传递信号。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具负责上管电源的设计；在 AIPE 的各个仓库中，只有本实验做了这件事。

它所需的最长导通时间来自调制方式。不连续调制每次把一个桥臂钳位在母线上 60°，开关次数因此减少；它是[三次谐波注入与空间矢量调制](/academy/power-electronics/third-harmonic-injection-and-svm-zh/)一课中公共信号的又一种选法，那一课没有讲到。[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/three-phase-inverter.md) 计算的是正弦-三角波调制的栅极信号，这种调制下每个桥臂在每个载波周期都动作。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- N. Mohan, T. M. Undeland, W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 第 3 版, Wiley, 2003：栅极与基极驱动电路一章。
- R. W. Erickson, D. Maksimović, *Fundamentals of Power Electronics*, 第 3 版, Springer, 2020。
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[栅极驱动必须做到什么](/academy/power-electronics/gate-drive-requirements-zh/)。下一课：[死区、米勒误导通与保护](/academy/power-electronics/dead-time-miller-turn-on-and-protection-zh/)。

---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/dc-dc-conversion/switching-cells-and-steady-state-balance.zh-CN.md
concept: switching-cells-and-steady-state-balance
covers: []
domain: power-electronics
en_url: /academy/power-electronics/switching-cells-and-steady-state-balance/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/switching_cell.py
labs:
- labs/power-electronics/switching_cell.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.topologies
next_links:
- title: 稳态等效电路：计入损耗的变比
  url: /academy/power-electronics/steady-state-equivalent-circuit-and-efficiency-zh/
permalink: /academy/power-electronics/switching-cells-and-steady-state-balance-zh/
prerequisite_links:
- title: 电容、电感与 RC/RL 暂态
  url: /academy/foundations/capacitors-inductors-and-rc-rl-transients-zh/
- title: 周期波形：平均值、有效值与谐波
  url: /academy/foundations/periodic-waveforms-average-rms-and-harmonics-zh/
- title: 用作开关的二极管与晶体管
  url: /academy/foundations/diodes-and-transistors-as-switches-zh/
render_with_liquid: false
source_path: curriculum/power-electronics/dc-dc-conversion/switching-cells-and-steady-state-balance.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 6578d269c216f05bd3d6aefb9778c14e2cc9dee11140a12f30ac3f6b13748532
title: 开关单元：Buck、Boost 与半桥
track: dc-dc-conversion
translation_status: machine-translation
translations:
  en: /academy/power-electronics/switching-cells-and-steady-state-balance/
  zh: /academy/power-electronics/switching-cells-and-steady-state-balance-zh/
zh_url: /academy/power-electronics/switching-cells-and-steady-state-balance-zh/
---

> 模块：`pe.topologies` · 变换器基础与拓扑，第 1 课 · 难度：本科 · 建议用时：50 分钟 · 实验：`labs/power-electronics/switching_cell.py`

电阻可以把电压降下来，但会把降掉的那部分变成热。完全导通或完全关断的开关几乎没有损耗，两只这样的开关加一只电感，就是本课程所有变换器的基本单元。

## 学完能做什么

- 用伏秒平衡求出开关单元在两个功率方向上的电压变换比（输出电压与输入电压之比）。
- 计算电感电流纹波以及每只开关的电流平均值和有效值。
- 认出 Buck 变换器、Boost 变换器和逆变器桥臂是同一个电路。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-cell.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-cell.zh-CN.svg" alt="一个电路：电压源接在两条母线之间，两只开关串联在母线之间，从它们之间的节点引出一只电感，通向电容和负载" loading="lazy"></picture></figure>

*图 1　接在高压端口与低压端口之间的开关单元。*

## 两个状态

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;c1-states&quot;,&quot;id&quot;:&quot;state&quot;,&quot;kind&quot;:&quot;steps&quot;,&quot;label&quot;:&quot;开关单元的状态&quot;,&quot;default&quot;:0,&quot;steps&quot;:[{&quot;frame&quot;:&quot;c1-states&quot;,&quot;value&quot;:&quot;上管导通&quot;,&quot;alt&quot;:&quot;上管闭合。粗线从电源经上管和电感到负载再返回：开关节点接到上母线，电感电流上升。&quot;,&quot;readouts&quot;:[[&quot;开关节点&quot;,&quot;24 V&quot;],[&quot;电感电压&quot;,&quot;+12 V&quot;],[&quot;电感电流&quot;,&quot;上升&quot;]]},{&quot;frame&quot;:&quot;c1-states.f02&quot;,&quot;value&quot;:&quot;下管导通&quot;,&quot;alt&quot;:&quot;下管闭合。粗线绕下管、电感和负载一圈：开关节点接到下母线，电源被断开，电感电流下降。&quot;,&quot;readouts&quot;:[[&quot;开关节点&quot;,&quot;0 V&quot;],[&quot;电感电压&quot;,&quot;−12 V&quot;],[&quot;电感电流&quot;,&quot;下降&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-states.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-states.zh-CN.svg" alt="上管闭合的开关单元：粗线从电源经上管和电感到负载再返回" loading="lazy"></picture></figure>

*图 2　开关单元的两个状态；这里画的是上管导通。在 AIPE 网站上，这幅图可以在两个状态之间切换。*

两只开关从不同时导通，否则电源被短路；除了这里忽略的短暂死区之外，也从不同时关断，否则电感电流没有通路。这样就只剩两个状态。上管导通时，开关节点的电位为 $$V_{high}$$；下管导通时，开关节点的电位为零。

电感承受的是开关节点与输出之间的电压差。它的电流在第一个状态上升，在第二个状态下降，并且从不中断。

## 占空比决定平均值

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;c1-duty&quot;,&quot;id&quot;:&quot;duty&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;上管的占空比&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;c1-duty.f01&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;占空比 10 %：每 10 微秒中开关节点有 1 微秒为 24 V，平均值即输出电压为 2.4 V；电感电流 0.5 A，纹波 0.14 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;2.4 V&quot;],[&quot;电感电流&quot;,&quot;0.5 A&quot;],[&quot;电流纹波&quot;,&quot;0.14 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f02&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;占空比 20 %：每 10 微秒中开关节点有 2 微秒为 24 V，平均值即输出电压为 4.8 V；电感电流 1.0 A，纹波 0.26 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;4.8 V&quot;],[&quot;电感电流&quot;,&quot;1.0 A&quot;],[&quot;电流纹波&quot;,&quot;0.26 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f03&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;占空比 30 %：每 10 微秒中开关节点有 3 微秒为 24 V，平均值即输出电压为 7.2 V；电感电流 1.5 A，纹波 0.34 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;7.2 V&quot;],[&quot;电感电流&quot;,&quot;1.5 A&quot;],[&quot;电流纹波&quot;,&quot;0.34 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f04&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;占空比 40 %：每 10 微秒中开关节点有 4 微秒为 24 V，平均值即输出电压为 9.6 V；电感电流 2.0 A，纹波 0.38 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;9.6 V&quot;],[&quot;电感电流&quot;,&quot;2.0 A&quot;],[&quot;电流纹波&quot;,&quot;0.38 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;占空比 50 %：每 10 微秒中开关节点有 5 微秒为 24 V，平均值即输出电压为 12.0 V；电感电流 2.5 A，纹波 0.40 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;12.0 V&quot;],[&quot;电感电流&quot;,&quot;2.5 A&quot;],[&quot;电流纹波&quot;,&quot;0.40 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f06&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;占空比 60 %：每 10 微秒中开关节点有 6 微秒为 24 V，平均值即输出电压为 14.4 V；电感电流 3.0 A，纹波 0.38 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;14.4 V&quot;],[&quot;电感电流&quot;,&quot;3.0 A&quot;],[&quot;电流纹波&quot;,&quot;0.38 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f07&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;占空比 70 %：每 10 微秒中开关节点有 7 微秒为 24 V，平均值即输出电压为 16.8 V；电感电流 3.5 A，纹波 0.34 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;16.8 V&quot;],[&quot;电感电流&quot;,&quot;3.5 A&quot;],[&quot;电流纹波&quot;,&quot;0.34 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f08&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;占空比 80 %：每 10 微秒中开关节点有 8 微秒为 24 V，平均值即输出电压为 19.2 V；电感电流 4.0 A，纹波 0.26 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;19.2 V&quot;],[&quot;电感电流&quot;,&quot;4.0 A&quot;],[&quot;电流纹波&quot;,&quot;0.26 A&quot;]]},{&quot;frame&quot;:&quot;c1-duty.f09&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;占空比 90 %：每 10 微秒中开关节点有 9 微秒为 24 V，平均值即输出电压为 21.6 V；电感电流 4.5 A，纹波 0.14 A。&quot;,&quot;readouts&quot;:[[&quot;输出电压&quot;,&quot;21.6 V&quot;],[&quot;电感电流&quot;,&quot;4.5 A&quot;],[&quot;电流纹波&quot;,&quot;0.14 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-duty.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-duty.zh-CN.svg" alt="上面是 0 到 24 V 之间的矩形开关节点电压，平均值 12 V；下面是围绕 2.5 A 的小三角波电感电流" loading="lazy"></picture></figure>

*图 3　占空比为 50 % 时的开关节点电压和电感电流。在 AIPE 网站上可以改变占空比。*

上管导通的时间在周期 $$T$$ 中所占的份额叫占空比 $$D$$。开关节点电压于是成为矩形波，平均值为

$$
\bar{v}_{sw} = D\,V_{high}
$$

电感和电容构成低通滤波器。它让平均值通过，把矩形波的交流部分挡住，所以输出是一个由占空比决定、近乎恒定的电压。

## 平衡给出变换比和纹波

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-balance.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-balance.zh-CN.svg" alt="上面是电感电压：半个周期为 +12 V，另外半个周期为 −12 V，两块面积相等。下面是电感电流，从 2.3 A 升到 2.7 A 再降回" loading="lazy"></picture></figure>

*图 4　一个周期内电感的伏秒平衡。*

稳态时电感电流周而复始，所以两个状态的伏秒相互抵消。把输出电压看作恒定：

$$
(V_{high} - V_{low})\,D\,T
$$

$$
{} = V_{low}\,(1 - D)\,T
$$

$$
\Rightarrow\quad V_{low} = D\,V_{high}
$$

只看第一个状态，就得到电流纹波的峰峰值：

$$
\Delta i_L = \frac{(V_{high} - V_{low})\,D\,T}{L}
$$

电容的电荷平衡说明，电感电流的平均值就是负载电流。电容只吸收纹波：在半个周期里，纹波是一个高为 $$\Delta i_L/2$$、底为 $$T/2$$ 的三角形，它的电荷使电压变化 $$\Delta i_L/(8 f C)$$（峰峰值）。

## 谁在承载电流

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-currents.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-currents.zh-CN.svg" alt="上面是上管电流：每个周期前一半那段电感电流。下面是下管电流：后一半那段。两者的平均值都是 1.25 A" loading="lazy"></picture></figure>

*图 5　两个开关位置的电流。*

每只开关在导通时承载电感电流。设 $$I_L$$ 为电感电流的平均值，上管电流的平均值为 $$D\,I_L$$，下管为 $$(1 - D)\,I_L$$。纹波较小时，它们的有效值分别为 $$\sqrt{D}\,I_L$$ 和 $$\sqrt{1 - D}\,I_L$$。

上管电流就是从电源取出的电流。它是斩波后的脉冲电流，而输出电流是平滑的。开关单元没有损耗时，$$V_{high}\,D\,I_L = V_{low}\,I_L$$：输入功率等于输出功率。

## 反过来用：Boost

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-boost.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-boost.zh-CN.svg" alt="同一个电路，12 V 电源在右边、电感之后，电容和负载在左边两条母线之间，电压为 24 V；箭头表示功率从右流向左" loading="lazy"></picture></figure>

*图 6　把电源和负载对调后的开关单元。*

平衡关系里并没有规定哪个端口是电源。把电源接在低压端口、负载接在另一个端口，同一个方程就读作

$$
V_{high} = \frac{V_{low}}{1 - D_{low}}
$$

其中 $$D_{low} = 1 - D$$ 是下管的占空比。电感电流现在流向电压更高的一侧：这就是 Boost 变换器。只要两只开关都能双向导通，开关单元就能向任一方向传递功率。

## 配上正弦：半桥桥臂

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/switching-cell/c1-half-bridge.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/switching-cell/c1-half-bridge.zh-CN.svg" alt="在 +400 V 和 −400 V 之间跳变的矩形电压，前半个周期脉冲宽、后半个周期脉冲窄，一条峰值 334.7 V 的正弦曲线穿过它" loading="lazy"></picture></figure>

*图 7　占空比按正弦变化时桥臂的开关节点电压。*

占空比不一定保持不变。让它围绕二分之一缓慢变化：仍以下母线为参考，开关节点电压的平均值就围绕 $$V_{high}$$ 的一半变化，这个电压此时叫直流母线电压。改以母线中点为参考，它就是交变的：

$$
\bar{v}_{sw} - \tfrac12 V_{high} = \left(D - \tfrac12\right) V_{high}
$$

这时开关单元就是逆变器的一个桥臂，即半桥。它的负载另一端接到母线中点，或接到第二个桥臂。

## 算例

开关单元的高压端口为 24 V，占空比 0.5，开关频率 100 kHz，电感 150 μH，电容 100 μF，负载 4.8 Ω。

1. 输出：0.5 × 24 V = 12 V，所以负载电流为 2.5 A，功率为 30 W。
2. 电感电流纹波：(24 − 12) V × 5 μs/150 μH = 0.4 A。
3. 电容电压纹波：$$\Delta i_L/(8 f C)$$ = 5 mV。
4. 每只开关：平均值 1.25 A，有效值 1.77 A。上管电流的平均值就是从电源取出的电流。
5. 按 Boost 来看：低压端口输入 12 V，占空比不变，输出 24 V。
6. 作为 800 V 母线上的桥臂，占空比在 0.0816 与 0.9184 之间变化：以母线中点为参考，开关节点电压平均值的峰值为 (0.9184 − 0.5) × 800 V = 334.7 V。

以上是对理想元件的计算，不是测量值。这里的开关导通时可以双向通过电流；如果有一个位置用的是二极管，轻载时电流会中断，这种情况见 [Buck converter fundamentals](/academy/power-electronics/buck-converter-fundamentals/)（英文）。

## 动手试试

```sh
python labs/power-electronics/switching_cell.py
python labs/power-electronics/switching_cell.py --duty 0.25
python labs/power-electronics/switching_cell.py --inductance 47e-6 --no-simulation
```

脚本只需要 Python，不使用任何 AIPE 工具。它把由平衡关系得到的结果与 `labs/power-electronics/buck_switching.py` 的逐步时域仿真对比（后者不用任何平衡关系），这部分被跳过时会说明。先预测：占空比为 0.25 时，电感电流纹波比 0.5 时大还是小？

## 自测

1. 开关单元的高压端口为 48 V，占空比 0.25。输出电压是多少？
2. 同一个单元的电感为 100 μH，开关频率 200 kHz。电感电流纹波是多少？
3. 它输出 5 A。上管和下管电流的平均值各是多少？
4. 按 Boost 来用，输入 12 V，要输出 48 V，下管的占空比应是多少？
5. 两只开关为什么不能同时导通，也不能同时关断？

<details markdown="1"><summary>答案</summary>

1. 0.25 × 48 V = 12 V。
2. $$T$$ = 5 μs，所以上管导通 1.25 μs：(48 − 12) V × 1.25 μs/100 μH = 0.45 A。
3. 上管：0.25 × 5 A = 1.25 A。下管：0.75 × 5 A = 3.75 A。
4. 由 $$48 = 12/(1 - D_{low})$$ 得 $$D_{low}$$ = 0.75。
5. 同时导通会经两只开关把电源短路。同时关断则电感电流没有通路，电感会把电压抬高，直到找到通路为止。实际电路中，每只开关两端并联的二极管在短暂的死区里提供这条通路。

</details>

## AIPE 中的应用

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/three-phase-inverter.md) 所建模的逆变器，三个桥臂就是三个这样的开关单元；第 6 步的 334.7 V 就是[正弦脉宽调制（SPWM）](/academy/power-electronics/sine-triangle-pwm-zh/)一课中的桥侧电压。这个软件包还能为连续导通的单个 Buck 级和 Boost 级计算电感量和电容量（`aipe_electrical.analysis.dcdc`），[Boost 变换器](/academy/power-electronics/boost-converter-fundamentals-zh/)一课的实验就拿它来对比。本课的实验脚本不使用任何 AIPE 工具，并用本仓库的开关仿真加以核对。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- R. W. Erickson, D. Maksimović, *Fundamentals of Power Electronics*, 第 3 版, Springer, 2020：变换器稳态分析一章。
- J. G. Kassakian, D. J. Perreault, G. C. Verghese, M. F. Schlecht, *Principles of Power Electronics*, 第 2 版, Cambridge University Press, 2023：开关变换器的形式与功能各章。
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[反馈、环路增益与稳定裕度](/academy/foundations/feedback-loop-gain-and-stability-margins-zh/)。下一课：[稳态等效电路：计入损耗的变比](/academy/power-electronics/steady-state-equivalent-circuit-and-efficiency-zh/)。

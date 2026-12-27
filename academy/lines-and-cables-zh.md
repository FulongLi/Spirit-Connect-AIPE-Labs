---
academic_references:
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/ac-power-networks/lines-and-cables.zh-CN.md
concept: lines-and-cables
covers: []
domain: power-systems
en_url: /academy/power-systems/lines-and-cables/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_lines.py
labs:
- labs/power-systems/ps_lines.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.components
next_links:
- title: 电网中的变压器：联结方式、联结组别与分接头
  url: /academy/power-systems/three-phase-transformer-connections-zh/
permalink: /academy/power-systems/lines-and-cables-zh/
prerequisite_links:
- title: 标幺制下的电网：从单线图到阻抗图
  url: /academy/power-systems/per-unit-network-and-single-line-diagram-zh/
render_with_liquid: false
source_path: curriculum/power-systems/ac-power-networks/lines-and-cables.zh-CN.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: f06fd43e1d0f6eb484427198a4b31ae7276c7b6b8d23f917422be9f1d3b3f3c7
title: 线路与电缆：电阻、电抗与电压降落
track: ac-power-networks
translation_status: machine-translation
translations:
  en: /academy/power-systems/lines-and-cables/
  zh: /academy/power-systems/lines-and-cables-zh/
zh_url: /academy/power-systems/lines-and-cables-zh/
---

<p class="academy-lesson-position">第 1 课（共 1 课）· 电力系统元件、输电与配电</p>

送到负载的每一千瓦都要经过导体，而导体要拿走它的一份：一部分电压和一部分功率。本课由馈线输送的功率求出这两者，并说明同样的负载为什么在低压电缆和高压线路上的表现不同。

## 学完能做什么

- 由每千米的数据算出电缆的串联阻抗和充电功率，并判断何时可以忽略电容。
- 由馈线输送的功率求出电压降落和损耗：用相量图，也用近似式 r p + x q。
- 解释电阻与电抗之比为什么决定了移动电压的是有功还是无功，并按载流量和电压允许范围校核馈线。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-cable.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-cable.zh-CN.svg" alt="电缆一相的电路：首端与末端之间，上面的导线中串联着电阻和电抗，下面是中性线，两端各跨接一只用虚线画出的电容；箭头标出两端的电压和电流" loading="lazy"></picture></figure>

*图 1　电缆 A 的一相：串联的电阻和电抗，以及被忽略的电容。*

电缆的数据按每千米、每相给出：串联电阻、串联电抗和对中性点的电容。课程网络的电缆为 0.32 + j0.08 Ω/km 和 0.30 μF/km。这些都是假设值，不代表任何产品；乘以长度就得到图 1 的电路。

即使没有负载，电容也要流过充电电流。设每相电容为 $$C$$（单位 F），线电压为 $$V$$（单位 V），角频率为 $$\omega$$（单位 rad/s），三相合计的无功功率（单位 var）为

$$
Q_c = \omega\,C\,V^2
$$

电缆 A 的充电功率为 6.0 var，而负载吸收的无功为 19.4 kvar：电容可以忽略，只剩下串联阻抗。它随长度增大，并与电压的平方成正比：同样的电容在 11 kV 下会产生 4.56 kvar。

## 用相量表示电压降落

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-drop.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-drop.zh-CN.svg" alt="由三个箭头组成的相量图：电阻上的压降沿电流方向指向右下方，电抗上的压降接在它的尖端并超前四分之一周，两者之和即电压降落，略低于水平轴线" loading="lazy"></picture></figure>

*图 2　电缆 A 的电压降落，在两个电压相量的尖端处放大；计算结果。*

设负载在末端电压 $$V_2$$ 下吸收电流 $$I$$。串联阻抗为 $$r + jx$$，全部用标幺值，则首端电压为

$$
V_1 = V_2 + (r + jx)\,I
$$

差值 $$\Delta V = V_1 - V_2$$ 是电压降落，它是一个相量。电压损耗则是两个幅值之差，对负载来说要紧的是它。

图 2 放大了两个相量尖端所在的地方。电阻上的压降与电流同方向，而电流滞后于电压；电抗上的压降超前四分之一周。两者之和为额定电压的 3.66 %，只比 $$V_2$$ 的方向低 11.8°，所以幅值增大 3.59 %，首端比末端滞后 0.41°。

## 规则 r p + x q

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-approximation.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-approximation.zh-CN.svg" alt="以额定电压百分数表示的三条水平条形：第一条由电阻与有功功率造成的长段和电抗与无功功率造成的短段组成；第二条是精确的电压损耗，与第一条一样长；第三条是电压降落，略长一些" loading="lazy"></picture></figure>

*图 3　电缆 A 的近似式两项、精确的电压损耗和电压降落。*

把负载写成标幺值 $$p + jq$$，并令 $$V_2$$ 为实轴上的 1 pu。于是 $$I = p - jq$$，电压降落分成沿电压方向的一部分和垂直于电压的一部分：

$$
\Delta V = (r p + x q) + j\,(x p - r q)
$$

垂直于一个长相量的小分量几乎不改变它的长度。在以电阻为主的电缆中 $$x p - r q$$ 为负，所以首端滞后。电压损耗就是沿电压方向的那一部分：

$$
\lvert V_1 \rvert - \lvert V_2 \rvert \approx r p + x q
$$

电缆中损耗的功率等于电阻乘以电流的平方：

$$
P_{loss} = r\,\lvert I \rvert^2 = r\,\frac{p^2 + q^2}{\lvert V_2 \rvert^2}
$$

## 哪种功率移动电压

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-ratio.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-ratio.zh-CN.svg" alt="四条分段条形：对本电缆，有功功率造成的部分长，无功功率造成的部分短，补偿无功几乎没有改变；对电阻和电抗对调后的线路，无功功率造成的部分更长，补偿它就消除了大部分电压损耗" loading="lazy"></picture></figure>

*图 4　同一负载经过本电缆和经过电阻、电抗对调后的线路，分别在有和没有负载无功的情况下。*

规则说得很直接：电阻作用于有功功率，电抗作用于无功功率。这条电缆的电阻是电抗的四倍。它的电压损耗几乎全由有功功率造成，补偿负载的无功只能把它从 3.59 % 降到 3.20 %。

把每千米的两个值对调，就像电压更高的架空线路那样。这是在实验脚本中做的一种变化，不属于课程设计。这时同一负载的电压损耗为 2.39 %，补偿无功之后为 0.85 %。

在以电抗为主的电网中，电压靠无功功率来维持。在低压电缆网络中，电压跟着有功功率走。

## 长度、允许范围与载流量

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps02-length&quot;,&quot;id&quot;:&quot;cable-length&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;电缆长度&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps02-length.f01&quot;,&quot;value&quot;:&quot;100 m&quot;,&quot;alt&quot;:&quot;100 m 的电缆，首端为额定电压：电压降落 0.92 %，末端电压 0.991 pu，在允许范围内；损耗 0.40 kW，电流 64.7 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.991 pu&quot;],[&quot;电缆损耗&quot;,&quot;0.40 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;在允许范围内&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f02&quot;,&quot;value&quot;:&quot;200 m&quot;,&quot;alt&quot;:&quot;200 m 的电缆，首端为额定电压：电压降落 1.87 %，末端电压 0.982 pu，在允许范围内；损耗 0.82 kW，电流 65.3 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.982 pu&quot;],[&quot;电缆损耗&quot;,&quot;0.82 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;在允许范围内&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f03&quot;,&quot;value&quot;:&quot;300 m&quot;,&quot;alt&quot;:&quot;300 m 的电缆，首端为额定电压：电压降落 2.83 %，末端电压 0.972 pu，在允许范围内；损耗 1.25 kW，电流 66.0 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.972 pu&quot;],[&quot;电缆损耗&quot;,&quot;1.25 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;在允许范围内&quot;]]},{&quot;frame&quot;:&quot;ps02-length&quot;,&quot;value&quot;:&quot;400 m&quot;,&quot;alt&quot;:&quot;400 m 的电缆，首端为额定电压：电压降落 3.81 %，末端电压 0.963 pu，在允许范围内；损耗 1.71 kW，电流 66.6 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.963 pu&quot;],[&quot;电缆损耗&quot;,&quot;1.71 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;在允许范围内&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f05&quot;,&quot;value&quot;:&quot;500 m&quot;,&quot;alt&quot;:&quot;500 m 的电缆，首端为额定电压：电压降落 4.81 %，末端电压 0.953 pu，在允许范围内；损耗 2.18 kW，电流 67.3 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.953 pu&quot;],[&quot;电缆损耗&quot;,&quot;2.18 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;在允许范围内&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f06&quot;,&quot;value&quot;:&quot;600 m&quot;,&quot;alt&quot;:&quot;600 m 的电缆，首端为额定电压：电压降落 5.83 %，末端电压 0.943 pu，低于允许范围；损耗 2.67 kW，电流 68.0 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.943 pu&quot;],[&quot;电缆损耗&quot;,&quot;2.67 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;低于允许范围&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f07&quot;,&quot;value&quot;:&quot;700 m&quot;,&quot;alt&quot;:&quot;700 m 的电缆，首端为额定电压：电压降落 6.88 %，末端电压 0.933 pu，低于允许范围；损耗 3.18 kW，电流 68.8 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.933 pu&quot;],[&quot;电缆损耗&quot;,&quot;3.18 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;低于允许范围&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f08&quot;,&quot;value&quot;:&quot;800 m&quot;,&quot;alt&quot;:&quot;800 m 的电缆，首端为额定电压：电压降落 7.95 %，末端电压 0.922 pu，低于允许范围；损耗 3.72 kW，电流 69.6 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.922 pu&quot;],[&quot;电缆损耗&quot;,&quot;3.72 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;低于允许范围&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f09&quot;,&quot;value&quot;:&quot;900 m&quot;,&quot;alt&quot;:&quot;900 m 的电缆，首端为额定电压：电压降落 9.05 %，末端电压 0.911 pu，低于允许范围；损耗 4.28 kW，电流 70.4 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.911 pu&quot;],[&quot;电缆损耗&quot;,&quot;4.28 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;低于允许范围&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f10&quot;,&quot;value&quot;:&quot;1000 m&quot;,&quot;alt&quot;:&quot;1000 m 的电缆，首端为额定电压：电压降落 10.18 %，末端电压 0.900 pu，低于允许范围；损耗 4.88 kW，电流 71.3 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.900 pu&quot;],[&quot;电缆损耗&quot;,&quot;4.88 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;低于允许范围&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f11&quot;,&quot;value&quot;:&quot;1100 m&quot;,&quot;alt&quot;:&quot;1100 m 的电缆，首端为额定电压：电压降落 11.34 %，末端电压 0.889 pu，低于允许范围；损耗 5.50 kW，电流 72.2 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.889 pu&quot;],[&quot;电缆损耗&quot;,&quot;5.50 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;低于允许范围&quot;]]},{&quot;frame&quot;:&quot;ps02-length.f12&quot;,&quot;value&quot;:&quot;1200 m&quot;,&quot;alt&quot;:&quot;1200 m 的电缆，首端为额定电压：电压降落 12.54 %，末端电压 0.877 pu，低于允许范围；损耗 6.16 kW，电流 73.2 A，载流量为 200 A。&quot;,&quot;readouts&quot;:[[&quot;末端电压&quot;,&quot;0.877 pu&quot;],[&quot;电缆损耗&quot;,&quot;6.16 kW&quot;],[&quot;对照电压允许范围&quot;,&quot;低于允许范围&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/ac-power-networks/ps02-length.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/ac-power-networks/ps02-length.zh-CN.svg" alt="上图是同一原点的两个箭头：略低于水平轴线的电压降落，以及方向更低的电流。下图是末端电压随电缆长度的变化，从 1 标幺值开始几乎沿直线下降，在 530 m 附近穿过 0.95 标幺值处的虚线" loading="lazy"></picture></figure>

*图 5　首端为额定电压时电缆的电压降落、电流和末端电压。在 AIPE 网站上可以改变电缆的长度。*

一条馈线要通过两项校核。它的电流必须低于电缆的载流量，这里是 200 A，由发热决定。它末端的电压必须留在允许范围内，这里是额定值上下各 5 %；这两个值都是假设值，不取自任何标准。

图 5 让首端保持额定电压，然后把电缆加长。400 m 时末端电压为 0.963 pu；超过 529 m 它就离开允许范围，而这时电流仍只有载流量的三分之一。

先起约束作用的是电压允许范围，远在载流量之前。损耗也随之增大，从 400 m 时的 1.71 kW 增加到 1200 m 时的 6.16 kW。算例则让末端保持额定电压：那里的损耗为 1.58 kW。

## 算例

电缆 A 带课程网络的负载，末端为额定电压；全部数值都是假设值。

1. 电缆：400 m 给出 0.128 + j0.032 Ω，即 0.08 + j0.02 pu。
2. 负载为 40 kW，功率因数 0.9（滞后），视在功率为 $$S = P/\cos\varphi$$，无功功率为 $$q = p \tan\varphi$$。它吸收的电流为 $$I = S/(\sqrt{3}\,V)$$ = 64.2 A。
3. 规则：r p + x q = 3.20 % + 0.39 % = 3.59 %。
4. 精确计算时，电压降落为 3.66 %，电压损耗为 3.59 %。
5. 电缆中的损耗为 1.58 kW。
6. 电容产生 6.0 var，而负载的无功为 19.4 kvar，所以忽略电容。

这是由假设数据得到的模型结果，不是测量值。

## 动手试试

```sh
python labs/power-systems/ps_lines.py
python labs/power-systems/ps_lines.py --length 800 --hold source
python labs/power-systems/ps_lines.py --r-per-km 0.08 --x-per-km 0.32 --no-sweep
```

脚本只需要 Python。它检查首端送出的功率等于负载加损耗，并检查规则与精确值之差小于其界限。

先预测：第二条命令把长度加倍，并让首端保持额定电压。末端还在允许范围内吗？损耗会加倍吗？

## 自测

1. 电缆 B 长 200 m，末端接一个 10 kW、功率因数为 1 的负载，末端为额定电压。求电压损耗和功率损耗。
2. 为什么电压损耗（幅值之差）小于电压降落（相量之差）？
3. 把电缆 A 的负载补偿到功率因数为 1，末端仍为额定电压。这时电缆中的损耗是多少？电压损耗有什么变化？
4. 2 km 这种电缆在 11 kV 下的充电功率是多少？
5. 首端为额定电压时，要让 20 kW、功率因数 0.9 的负载留在允许范围内，电缆最长可以是多少？

<details markdown="1"><summary>答案</summary>

1. 电缆为 0.04 + j0.01 pu，负载为 0.1 pu，所以 r p = 0.40 %；没有无功，这就是全部。损耗为 $$r\,p^2$$ = 0.0004 pu = 40 W。
2. 电压降落是一个相量，它并不恰好沿电压的方向。只有沿电压方向的分量改变幅值，垂直的分量主要使相量转动。这里 3.66 % 的电压降落给出 3.59 % 的电压损耗。
3. 电流随功率因数下降，损耗随其平方下降：$$1.58\ \mathrm{kW} \times 0.9^2$$ = 1.28 kW，减少 19 %。电压损耗只从 3.59 % 降到 3.20 %，因为它主要由电阻造成。
4. $$Q_c = \omega C V^2$$，取 0.60 μF 和 11 kV：22.8 kvar。
5. 功率减半，每米的电压损耗也减半，所以长度加倍：1058 m，而不是 529 m。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具计算馈线的电压损耗。电缆 A 和电缆 B 是 `labs/power-systems/network_design.py` 中课程网络的两条馈线；后面的实验脚本都从那里取它们的阻抗。

## 参考资料

延伸阅读；本课没有转载以下任何内容。

- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[标幺制下的电网：从单线图到阻抗图](/academy/power-systems/per-unit-network-and-single-line-diagram-zh/)。下一课：[电网中的变压器：联结方式、联结组别与分接头](/academy/power-systems/three-phase-transformer-connections-zh/)。

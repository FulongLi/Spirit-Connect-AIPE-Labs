---
academic_references:
- mit-6-061-2011
- mit-22-081j-2010
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/hosting-capacity-and-voltage-rise.zh-CN.md
concept: hosting-capacity-and-voltage-rise
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/hosting-capacity-and-voltage-rise/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_hosting_capacity.py
labs:
- labs/renewable-energy/re_hosting_capacity.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.integration
next_links:
- title: 波动性：功率爬坡、平滑与限电
  url: /academy/renewable-energy/variability-ramps-and-smoothing-zh/
permalink: /academy/renewable-energy/hosting-capacity-and-voltage-rise-zh/
prerequisite_links:
- title: 从阵列到电网：系统结构与直流母线
  url: /academy/renewable-energy/pv-inverter-architectures-zh/
- title: 线路与电缆：电阻、电抗与电压降落
  url: /academy/power-systems/lines-and-cables-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/hosting-capacity-and-voltage-rise.zh-CN.md
source_revision: 3e7d2ce374f51a185b99087f741dae169391d450
source_sha256: 089ec929b2e1551ff5907462e1f6672bd36b42e45b2d109923ea9f7ee410a106
title: 电压抬升与承载力：一条馈线能接纳多少
track: grid-integration-and-systems
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/hosting-capacity-and-voltage-rise/
  zh: /academy/renewable-energy/hosting-capacity-and-voltage-rise-zh/
zh_url: /academy/renewable-energy/hosting-capacity-and-voltage-rise-zh/
---

> 模块：`re.integration` · 并网集成与稳定性，第 1 课 · 难度：本科 · 建议用时：45 分钟 · 实验：`labs/renewable-energy/re_hosting_capacity.py`

馈线本来是为向下给负载送电而建的，电压沿途下降。接在末端的电站向上送电，电压反而上升。一条馈线能接纳多少发电，首先是这个抬升的问题。

## 学完能做什么

- 根据注入的有功功率、无功功率和馈线阻抗，计算并网点的电压抬升。
- 针对给定的电压允许范围求馈线的承载力，并说出还有什么在限制它。
- 说明吸收无功功率或限制有功功率怎样降低电压抬升、各自的代价是什么，并解释为什么要校核的是负载最小、发电最大的情况。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-feeder.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-feeder.zh-CN.svg" alt="一幅单线图：上方是电网和母线 1，变压器 T1 向下接到母线 2，从那里电缆 A 通向接有负载的母线 3，电缆 B 通向接有电站的母线 4；电缆 B 旁的箭头从电站指向上方" loading="lazy"></picture></figure>

*图 1　课程电网，电站接在母线 4。*

电网稳住母线 1 的电压。它与电站之间是变压器和电缆 B，合计电阻为 $$R$$，电抗为 $$X$$，也就是[线路与电缆：电阻、电抗与电压降落](/academy/power-systems/lines-and-cables-zh/)中的那两个量。电站注入有功功率 $$P$$ 和无功功率 $$Q$$ 时，它所在母线的电压 $$V$$ 大约抬升

$$
\frac{\Delta V}{V} \approx \frac{R\,P + X\,Q}{V^2}
$$

低压电缆的 $$R$$ 与 $$X$$ 一样大甚至更大，所以改变电压的是有功功率。这与输电线路正好相反，那里起主导作用的是电抗。这个电网的所有参数都是假设的。

## 电压抬升与电压允许范围

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re11-rise&quot;,&quot;id&quot;:&quot;generation-at-bus-4&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;接在母线 4 的发电功率&quot;,&quot;default&quot;:1,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re11-rise.f01&quot;,&quot;value&quot;:&quot;0 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 0 kW 发电、馈线上没有负载时，该处电压为 1.000 pu，抬升 0.00 %；变压器 T1 的负载率为 0 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.000 pu&quot;],[&quot;电压抬升&quot;,&quot;0.00 %&quot;],[&quot;T1 的负载率&quot;,&quot;0 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise&quot;,&quot;value&quot;:&quot;12 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 12 kW 发电、馈线上没有负载时，该处电压为 1.006 pu，抬升 0.59 %；变压器 T1 的负载率为 12 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.006 pu&quot;],[&quot;电压抬升&quot;,&quot;0.59 %&quot;],[&quot;T1 的负载率&quot;,&quot;12 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f03&quot;,&quot;value&quot;:&quot;24 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 24 kW 发电、馈线上没有负载时，该处电压为 1.012 pu，抬升 1.18 %；变压器 T1 的负载率为 24 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.012 pu&quot;],[&quot;电压抬升&quot;,&quot;1.18 %&quot;],[&quot;T1 的负载率&quot;,&quot;24 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f04&quot;,&quot;value&quot;:&quot;36 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 36 kW 发电、馈线上没有负载时，该处电压为 1.018 pu，抬升 1.75 %；变压器 T1 的负载率为 35 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.018 pu&quot;],[&quot;电压抬升&quot;,&quot;1.75 %&quot;],[&quot;T1 的负载率&quot;,&quot;35 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f05&quot;,&quot;value&quot;:&quot;48 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 48 kW 发电、馈线上没有负载时，该处电压为 1.023 pu，抬升 2.32 %；变压器 T1 的负载率为 47 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.023 pu&quot;],[&quot;电压抬升&quot;,&quot;2.32 %&quot;],[&quot;T1 的负载率&quot;,&quot;47 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f06&quot;,&quot;value&quot;:&quot;60 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 60 kW 发电、馈线上没有负载时，该处电压为 1.029 pu，抬升 2.88 %；变压器 T1 的负载率为 58 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.029 pu&quot;],[&quot;电压抬升&quot;,&quot;2.88 %&quot;],[&quot;T1 的负载率&quot;,&quot;58 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f07&quot;,&quot;value&quot;:&quot;72 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 72 kW 发电、馈线上没有负载时，该处电压为 1.034 pu，抬升 3.42 %；变压器 T1 的负载率为 70 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.034 pu&quot;],[&quot;电压抬升&quot;,&quot;3.42 %&quot;],[&quot;T1 的负载率&quot;,&quot;70 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f08&quot;,&quot;value&quot;:&quot;84 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 84 kW 发电、馈线上没有负载时，该处电压为 1.040 pu，抬升 3.96 %；变压器 T1 的负载率为 81 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.040 pu&quot;],[&quot;电压抬升&quot;,&quot;3.96 %&quot;],[&quot;T1 的负载率&quot;,&quot;81 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f09&quot;,&quot;value&quot;:&quot;96 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 96 kW 发电、馈线上没有负载时，该处电压为 1.045 pu，抬升 4.49 %；变压器 T1 的负载率为 92 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.045 pu&quot;],[&quot;电压抬升&quot;,&quot;4.49 %&quot;],[&quot;T1 的负载率&quot;,&quot;92 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f10&quot;,&quot;value&quot;:&quot;108 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 108 kW 发电、馈线上没有负载时，该处电压为 1.050 pu，抬升 5.02 %；变压器 T1 的负载率为 103 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.050 pu&quot;],[&quot;电压抬升&quot;,&quot;5.02 %&quot;],[&quot;T1 的负载率&quot;,&quot;103 %&quot;]]},{&quot;frame&quot;:&quot;re11-rise.f11&quot;,&quot;value&quot;:&quot;120 kW&quot;,&quot;alt&quot;:&quot;母线 4 接入 120 kW 发电、馈线上没有负载时，该处电压为 1.055 pu，抬升 5.53 %；变压器 T1 的负载率为 114 %。&quot;,&quot;readouts&quot;:[[&quot;母线 4 的电压&quot;,&quot;1.055 pu&quot;],[&quot;电压抬升&quot;,&quot;5.53 %&quot;],[&quot;T1 的负载率&quot;,&quot;114 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-rise.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-rise.zh-CN.svg" alt="母线 4 的电压随接入发电功率变化的图：三条上升的线分别对应最小负载、满负载和最小负载并吸收无功，一条虚线表示电压允许范围上限" loading="lazy"></picture></figure>

*图 2　母线 4 的电压与发电功率的关系。在 AIPE 网站上可以改变发电功率。*

电网要把电压保持在一个带内，这里是额定值上下各 5 %。这个电压允许范围是课程电网的规划值，不是任何标准的数字。承载力就是电压到达电压允许范围上限时的发电功率：

$$
P_{max} \approx \frac{\Delta V_{max}}{V}\cdot\frac{V^2}{R}
$$

要校核的是最小负载的情况，这里取为完全没有负载，变压器的空载损耗也没有计入。馈线上的负载把电压拉低，留出了余地；满负载时同一座电站的电压低 1.2 %。所以最不利的时刻是阳光很好而家里没人的那个小时。

## 还有什么限制它

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-limits.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-limits.zh-CN.svg" alt="四根横条，表示到达各限值时的发电功率：电压允许范围、变压器额定容量、电缆载流量，以及远低于它们的课程电站" loading="lazy"></picture></figure>

*图 3　到达各个限值时的发电功率，旁边是课程电站。*

电压只是三个限值之一。电流不能超过电缆的载流量，功率不能超过变压器的额定容量。

在这条馈线上电压和变压器两个限值靠得很近，电缆的限值远一些。变压器最先到达，所以承载力是 104.9 kW。

课程电站只有它的十分之一。它使所在母线的电压抬升 0.5 %，离每个限值都很远。当许多这样的电站共用一条馈线时，这个问题才变得现实。

## 无功功率还是限电

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-remedies.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-remedies.zh-CN.svg" alt="四根横条，分成两组：功率因数为 1 时和吸收无功时的电压抬升，以及两种情况下的损耗" loading="lazy"></picture></figure>

*图 4　吸收无功功率对电压抬升和损耗的影响。*

公式有两项，逆变器可以让第二项变成负的：它吸收无功功率。功率因数为 0.9 时，电压允许范围边缘处的抬升按精确计算从 5.0 % 降到 2.5 %。

它在这里这么有效，靠的是变压器：通路上的电抗大部分在变压器里。只看电缆的话，它的电抗很小，同样的无功功率起的作用要小得多。

代价是电流。同样的有功功率现在要用更大的电流输送，损耗从 5.25 kW 增加到 6.81 kW，变压器还要承担不做功的视在功率。在这里，电压还没得到什么好处，变压器就已经过载了。

另一种办法是限电：发得比阳光能给的少。它总是有效，代价正好是放弃的那部分能量。

## 潮流反向

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re11-reverse.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re11-reverse.zh-CN.svg" alt="变压器从电网取用的有功功率随发电功率变化的图：满负载时这条线从零以上出发，发电超过负载后穿过零线；最小负载时始终在零线以下" loading="lazy"></picture></figure>

*图 5　有负载和没有负载时流过变压器的功率。*

另一条电缆上带着 40 kW 的满负载时，发电功率达到 42.5 kW，变压器就不再从电网取电，超过之后向电网送电。这时功率向上流过原本按向下流动整定的设备：电压调节和保护可能都只假设了一个方向。

## 算例

课程电站接在课程电网的母线 4，馈线上没有负载。所有数值均为假设。

1. 从母线 1 到母线 4，这条通路折算到 400 V 的电阻为 0.080 Ω，电抗为 0.078 Ω。
2. 电站以功率因数 1 注入 10 kW。估算式给出 0.080 Ω × 10 kW / (400 V)²，即抬升 0.5 %。
3. 5 % 的电压允许范围在十倍于此的功率处到达：估算为 100 kW，精确计算为 107.6 kW。
4. 变压器在 104.9 kW 时达到额定容量，略早于此。
5. 按功率因数 0.9 吸收无功，可以把抬升减半到 2.5 %，同时损耗从 5.25 kW 增加到 6.81 kW。

这些是带假设参数的模型的结果，不是测量值，也不是接入系统研究。

## 动手试试

```sh
python labs/renewable-energy/re_hosting_capacity.py
python labs/renewable-energy/re_hosting_capacity.py --generation 120
```

脚本只需要 Python。它从 `network_design.py` 取电网，从 `plant_design.py` 取电站。

先预测：母线 4 接入 120 kW 时电压已超出电压允许范围。变压器还在额定容量之内吗？

## 自测

1. 一条馈线折算到 400 V 的电阻为 0.2 Ω。功率因数为 1 的 20 kW 使末端电压抬升多少？
2. 电压允许范围为 4 %。按估算式，这条馈线的承载力是多少？
3. 它的电抗为 0.1 Ω。要抵消这 20 kW 造成的抬升，需要吸收多少无功功率？
4. 一条馈线带 15 kW 负载，末端发电 25 kW。不计损耗，馈线首端的功率朝哪个方向流？
5. 为什么承载力要在最小负载而不是满负载下校核？

<details markdown="1"><summary>答案</summary>

1. 0.2 Ω × 20 000 W / (400 V)² = 2.5 %。
2. 0.04 × (400 V)² / 0.2 Ω = 32 kW。
3. 由 R P = X Q 得 Q = 0.2 × 20 / 0.1 = 40 kvar。
4. 向上，流向电网：10 kW。
5. 负载使馈线沿途的电压降低，所以有负载时离电压允许范围上限的余地更大。电压最高出现在发电最大而负载最小的时候。

</details>

## AIPE 中的应用

AIPE 还没有计算承载力的工具；这些数字以实验脚本为准。电网只在 [`network_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/network_design.py) 中定义一次，电力系统各课共用它。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/
- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[风力发电机及其变换器](/academy/renewable-energy/wind-generator-and-converter-concepts-zh/)。下一课：[波动性：功率爬坡、平滑与限电](/academy/renewable-energy/variability-ramps-and-smoothing-zh/)。

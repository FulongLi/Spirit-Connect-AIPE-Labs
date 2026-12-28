---
academic_references:
- mit-10-626-2014
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/energy-storage/battery-management-and-charging.zh-CN.md
concept: battery-management-and-charging
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/battery-management-and-charging/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_battery_charging.py
labs:
- labs/renewable-energy/re_battery_charging.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.batteries
next_links:
- title: 风力机：风中的功率与功率曲线
  url: /academy/renewable-energy/wind-turbine-power-and-control-regions-zh/
permalink: /academy/renewable-energy/battery-management-and-charging-zh/
prerequisite_links:
- title: 把电池看成电路：开路电压、内阻与荷电状态
  url: /academy/renewable-energy/battery-models-and-state-of-charge-zh/
- title: 级联环路、限幅与抗积分饱和
  url: /academy/power-electronics/cascaded-loops-limits-and-anti-windup-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/energy-storage/battery-management-and-charging.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: aae325e4b5b3718e02738bb4d0812163f76b027cc9193309ca6038865bf672dd
title: 电池管理：限值、均衡与充电
track: energy-storage
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/battery-management-and-charging/
  zh: /academy/renewable-energy/battery-management-and-charging-zh/
zh_url: /academy/renewable-energy/battery-management-and-charging-zh/
---

> 模块：`re.batteries` · 电池技术与管理，第 2 课 · 难度：本科 · 建议用时：45 分钟 · 实验：`labs/renewable-energy/re_battery_charging.py`

电池是一串单体，而一串单体安全与否，取决于最接近限值的那一个。本课跟随监视每个单体的那套系统，以及它所允许的充电过程：先定电流，再定电压。

## 学完能做什么

- 说出电池管理系统监视什么，以及到了限值时它做什么。
- 跟随一次先恒流、后恒压的完整充电，并计算每个阶段持续多久。
- 解释串联的单体为什么会逐渐分化，计算被动均衡需要多长时间，并说明变换器怎样执行充电。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re08-charge.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re08-charge.zh-CN.svg" alt="两幅两小时的图：充电电流先保持不变，接近结束时陡降；单体电压长时间几乎水平，然后陡升到上限并保持不变" loading="lazy"></picture></figure>

*图 1　电站电池的一次完整充电：电流和单体电压随时间的变化。*

充电分两个阶段。第一阶段变换器保持电流，单体电压由荷电状态决定。第二阶段单体已经达到它允许的最高电压，变换器保持这个电压，电流自己衰减下去。

电池就是课程电站的那一组：128 个单体串联，接在双向变换器后面。所有参数都是假设的，开路电压是一条数值为假设的典型曲线。

## 电池管理系统监视什么

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re08-watch.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re08-watch.zh-CN.svg" alt="电池、接触器、变换器和直流母线的单线图；下方的方框取得单体电压、温度和电流，向变换器给出电流限值，向接触器给出指令" loading="lazy"></picture></figure>

*图 2　单体与变换器之间的电池管理系统。*

电池管理系统测量每个单体的电压、电池组的电流和沿电池组各处的温度，并维持一个荷电状态的估计值，[把电池看成电路](/academy/renewable-energy/battery-models-and-state-of-charge-zh/)已经讲过。每个量都有一个允许的范围。单体电压不得高于最高值，也不得低于最低值；电流在两个方向上都有限值；太冷的单体不能充电，太热的单体根本不能使用。

到了限值，系统有两种手段。它可以降低允许变换器使用的电流，直到零，这是正常的做法。如果这样还不行，它就断开接触器，电池组退出运行。

## 两个阶段

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re08-phases&quot;,&quot;id&quot;:&quot;charging-current&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;充电电流&quot;,&quot;default&quot;:9,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re08-phases.f01&quot;,&quot;value&quot;:&quot;2.5 A&quot;,&quot;alt&quot;:&quot;以 2.5 A 充电时，单体在荷电状态为 99.6 % 时达到电压上限。电池组在 18.01 h 后充满，其中恒压阶段占 0.00 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;18.01 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.00 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;99.6 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases.f02&quot;,&quot;value&quot;:&quot;5 A&quot;,&quot;alt&quot;:&quot;以 5 A 充电时，单体在荷电状态为 99.2 % 时达到电压上限。电池组在 9.02 h 后充满，其中恒压阶段占 0.06 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;9.02 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.06 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;99.2 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases.f03&quot;,&quot;value&quot;:&quot;7.5 A&quot;,&quot;alt&quot;:&quot;以 7.5 A 充电时，单体在荷电状态为 98.8 % 时达到电压上限。电池组在 6.04 h 后充满，其中恒压阶段占 0.09 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;6.04 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.09 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;98.8 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases.f04&quot;,&quot;value&quot;:&quot;10 A&quot;,&quot;alt&quot;:&quot;以 10 A 充电时，单体在荷电状态为 98.3 % 时达到电压上限。电池组在 4.56 h 后充满，其中恒压阶段占 0.12 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;4.56 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.12 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;98.3 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases.f05&quot;,&quot;value&quot;:&quot;12.5 A&quot;,&quot;alt&quot;:&quot;以 12.5 A 充电时，单体在荷电状态为 97.9 % 时达到电压上限。电池组在 3.67 h 后充满，其中恒压阶段占 0.14 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;3.67 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.14 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;97.9 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases.f06&quot;,&quot;value&quot;:&quot;15 A&quot;,&quot;alt&quot;:&quot;以 15 A 充电时，单体在荷电状态为 97.5 % 时达到电压上限。电池组在 3.08 h 后充满，其中恒压阶段占 0.15 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;3.08 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.15 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;97.5 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases.f07&quot;,&quot;value&quot;:&quot;17.5 A&quot;,&quot;alt&quot;:&quot;以 17.5 A 充电时，单体在荷电状态为 97.1 % 时达到电压上限。电池组在 2.67 h 后充满，其中恒压阶段占 0.17 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;2.67 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.17 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;97.1 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases.f08&quot;,&quot;value&quot;:&quot;20 A&quot;,&quot;alt&quot;:&quot;以 20 A 充电时，单体在荷电状态为 96.7 % 时达到电压上限。电池组在 2.35 h 后充满，其中恒压阶段占 0.18 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;2.35 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.18 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;96.7 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases.f09&quot;,&quot;value&quot;:&quot;22.5 A&quot;,&quot;alt&quot;:&quot;以 22.5 A 充电时，单体在荷电状态为 96.3 % 时达到电压上限。电池组在 2.11 h 后充满，其中恒压阶段占 0.19 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;2.11 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.19 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;96.3 %&quot;]]},{&quot;frame&quot;:&quot;re08-phases&quot;,&quot;value&quot;:&quot;25 A&quot;,&quot;alt&quot;:&quot;以 25 A 充电时，单体在荷电状态为 95.8 % 时达到电压上限。电池组在 1.92 h 后充满，其中恒压阶段占 0.20 h。&quot;,&quot;readouts&quot;:[[&quot;充满所需时间&quot;,&quot;1.92 h&quot;],[&quot;其中恒压阶段&quot;,&quot;0.20 h&quot;],[&quot;达到电压上限时的荷电状态&quot;,&quot;95.8 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re08-phases.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re08-phases.zh-CN.svg" alt="两幅随荷电状态变化的图：充电电流先保持不变，接近充满时下降；单体电压高于虚线表示的开路电压，在快充满时碰到上限" loading="lazy"></picture></figure>

*图 3　电流和单体电压随荷电状态的变化。在 AIPE 网站上可以改变充电电流。*

电流 $$i$$ 流入单体时，它的电压 $$v$$ 高于该荷电状态 $$s$$ 下的开路电压 $$v_{oc}$$，高出的部分是 RC 环节稳定之后电阻 $$R_0$$ 和 $$R_1$$ 上的压降：

$$
v = v_{oc}(s) + i\,(R_0 + R_1)
$$

所以单体在充满之前就达到上限，电流越大到得越早。这一刻电池组吸收 11.7 kW，是整个充电过程中最大的。

在此之前，时间由要存入的电荷量决定。设容量为 $$Q$$，库仑效率为 $$\eta_c$$，这一阶段开始和结束时的荷电状态为 $$s_0$$ 和 $$s_1$$：

$$
t_{CC} = \frac{(s_1 - s_0)\,Q}{\eta_c\,I}
$$

此后保持电压不变。随着单体逐渐充满，开路电压向上限靠拢，剩下的压降越来越小，电流也随之下降。电流降到约定的小电流时，充电结束。

## 单体逐渐分化

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re08-balance.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re08-balance.zh-CN.svg" alt="三条下降的直线，表示某个单体比其他单体多出的电荷量随时间的变化；中间一条在 10 小时后降到零" loading="lazy"></picture></figure>

*图 4　被动均衡：某个单体多出的电荷量随时间的变化。*

串联的单体流过同样的电流，但没有两个单体的容量和静置时损失的电荷完全相同。许多次循环之后，就有一个单体超前。它最先达到电压上限，所有单体的充电都必须停下，其余单体就充不满。

被动均衡在超前的单体两端接一只电阻，用小电流 $$I_{bal}$$ 给它放电，变成热。多出的电荷量 $$\Delta Q$$ 需要的时间是

$$
t = \frac{\Delta Q}{I_{bal}}
$$

它很慢，也不需要快：单体的分化要经过几个星期。

## 变换器执行充电

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re08-control.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re08-control.zh-CN.svg" alt="一幅框图：带 PI 控制器和限幅器的电压环给出电池电流的给定值；带 PI 控制器的电流环给出变换器的占空比；电池电流和单体电压被反馈回来" loading="lazy"></picture></figure>

*图 5　充电时变换器的控制。*

两个阶段之间不需要在两个控制器之间切换。外环把单体电压保持在上限，它的输出即电流给定值，被限制在充电电流以内。

充电初期电压远低于上限，限幅器起作用，由电流环保持电流。电压到达上限时，外环退出限幅并接管控制。

这就是[级联环路、限幅与抗积分饱和](/academy/power-electronics/cascaded-loops-limits-and-anti-windup-zh/)里的结构。电池管理系统的限值也从同一个地方进入：它调低限幅器。

## 算例

课程电站的电池，从窗口下限充到满。所有数值均为假设。

1. 128 个单体中的每一个都必须保持在 2.50 V 和 3.65 V 之间，电池组电流不超过 25 A。
2. 从 10 % 开始以 25 A 充电，单体电压比开路电压高 0.125 V。1.73 h 后，在 95.8 % 时达到 3.65 V。
3. 保持这个电压，再过 0.20 h，电流降到截止电流 2.5 A。充电在 99.6 % 时结束，共用 1.92 h。
4. 超前 1 Ah 的单体用 0.1 A 均衡需要 10 h。不做均衡的话，它使电池组有 0.41 kWh 用不上。

以上是一个参数为假设值的模型的结果，不是测量值。

## 动手试试

```sh
python labs/renewable-energy/re_battery_charging.py
python labs/renewable-energy/re_battery_charging.py --current 5
python labs/renewable-energy/re_battery_charging.py --imbalance 2
```

脚本只需要 Python。单体、限值和均衡电流都取自 `plant_design.py`。

先预测：电池组用 5 A 而不是 25 A 充电。恒压阶段变长还是变短？

## 自测

1. 一个 100 Ah 的单体以 40 A 从 20 % 充到 80 %；库仑效率取 1。需要多长时间？
2. 某单体的开路电压是 3.40 V，总电阻 4 mΩ。30 A 流入时它的电压是多少？
3. 同一个单体不得超过 3.65 V。以 30 A 充电时，恒流阶段在开路电压为多少时结束？
4. 一个单体超前 0.6 Ah，均衡电流为 0.15 A。均衡需要多久？
5. 为什么串联电池组在第一个单体充满时就必须停止充电，尽管其他单体还没有充满？

<details markdown="1"><summary>答案</summary>

1. 60 Ah/40 A = 1.5 h。
2. 3.40 V + 30 A × 0.004 Ω = 3.52 V。
3. 3.65 V − 0.12 V = 3.53 V。
4. 0.6 Ah/0.15 A = 4 h。
5. 所有单体流过同样的电流，继续给其他单体充电，就会把已充满的单体推到电压上限以上。上限针对每一个单体，而不是针对平均值。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具对充电过程建模；这些数以本实验为准。单体就是上一课的那个单体，开路电压和电阻都相同，取自 `plant_design.py`。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 10.626 — Electrochemical Energy Systems (Spring 2014), https://ocw.mit.edu/courses/10-626-electrochemical-energy-systems-spring-2014/
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[把电池看成电路：开路电压、内阻与荷电状态](/academy/renewable-energy/battery-models-and-state-of-charge-zh/)。下一课：[风力机：风中的功率与功率曲线](/academy/renewable-energy/wind-turbine-power-and-control-regions-zh/)。

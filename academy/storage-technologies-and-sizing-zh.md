---
academic_references:
- mit-10-626-2014
- mit-22-081j-2010
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/energy-storage/storage-technologies-and-sizing.zh-CN.md
concept: storage-technologies-and-sizing
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/storage-technologies-and-sizing/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_storage_sizing.py
labs:
- labs/renewable-energy/re_storage_sizing.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.storage
next_links:
- title: 把电池看成电路：开路电压、内阻与荷电状态
  url: /academy/renewable-energy/battery-models-and-state-of-charge-zh/
permalink: /academy/renewable-energy/storage-technologies-and-sizing-zh/
prerequisite_links:
- title: 能量、功率与效率：衡量一个电源能提供多少
  url: /academy/renewable-energy/energy-power-and-conversion-efficiency-zh/
- title: 稳态等效电路：计入损耗的变比
  url: /academy/power-electronics/steady-state-equivalent-circuit-and-efficiency-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/energy-storage/storage-technologies-and-sizing.zh-CN.md
source_revision: 3e7d2ce374f51a185b99087f741dae169391d450
source_sha256: 26457ff475626caeba3f34659e41eec56f82691a6e4686f2a4d56cf7c9d1ffbf
title: 储能：能量、功率与循环次数
track: energy-storage
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/storage-technologies-and-sizing/
  zh: /academy/renewable-energy/storage-technologies-and-sizing-zh/
zh_url: /academy/renewable-energy/storage-technologies-and-sizing-zh/
---

> 模块：`re.storage` · 储能，第 1 课 · 难度：本科 · 建议用时：45 分钟 · 实验：`labs/renewable-energy/re_storage_sizing.py`

太阳在中午供电，负荷在晚上用电。储能把能量从前者搬到后者。它能不能做到，取决于三件事：能存多少，充放有多快，途中损失多少。

## 学完能做什么

- 用能量、功率、持续时间和充放电效率描述一个储能，并把各类储能放到功率与持续时间的图上。
- 为一项任务确定储能的大小：把一天的富余电能搬到晚上。
- 逐个环节计算电站电池通路的充放电效率。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re06-duty.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re06-duty.zh-CN.svg" alt="电站在合成日内的净功率曲线：中午前后有一段高于零，标为富余；早晨和晚上低于零，标为缺额" loading="lazy"></picture></figure>

*图 1　任务：课程电站在合成日内的净功率。*

净功率是阵列加风力机的功率减去负载功率，都折算到直流母线。它为正时有富余可存，为负时有缺额要补。两块面积是能量，两个峰值是功率。

这一天的富余是 28.8 kWh，峰值 5.75 kW。从下午到午夜的缺额是 34.2 kWh，峰值 8.06 kW。这一天是合成的，所有参数都是假设的。

## 能量、功率与持续时间

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re06-duration&quot;,&quot;id&quot;:&quot;discharge-power&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;放电功率&quot;,&quot;default&quot;:9,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re06-duration.f01&quot;,&quot;value&quot;:&quot;1 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 1 kW 时，电池的可用能量可持续 16.46 h，送出 16.46 kWh；单体电阻损失了流出能量的 0.4 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;16.46 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;16.46 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;0.4 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration.f02&quot;,&quot;value&quot;:&quot;2 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 2 kW 时，电池的可用能量可持续 8.20 h，送出 16.40 kWh；单体电阻损失了流出能量的 0.7 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;8.20 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;16.40 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;0.7 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration.f03&quot;,&quot;value&quot;:&quot;3 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 3 kW 时，电池的可用能量可持续 5.44 h，送出 16.33 kWh；单体电阻损失了流出能量的 1.1 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;5.44 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;16.33 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;1.1 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration.f04&quot;,&quot;value&quot;:&quot;4 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 4 kW 时，电池的可用能量可持续 4.07 h，送出 16.27 kWh；单体电阻损失了流出能量的 1.5 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;4.07 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;16.27 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;1.5 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration.f05&quot;,&quot;value&quot;:&quot;5 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 5 kW 时，电池的可用能量可持续 3.24 h，送出 16.21 kWh；单体电阻损失了流出能量的 1.9 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;3.24 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;16.21 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;1.9 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration.f06&quot;,&quot;value&quot;:&quot;6 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 6 kW 时，电池的可用能量可持续 2.69 h，送出 16.15 kWh；单体电阻损失了流出能量的 2.3 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;2.69 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;16.15 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;2.3 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration.f07&quot;,&quot;value&quot;:&quot;7 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 7 kW 时，电池的可用能量可持续 2.30 h，送出 16.09 kWh；单体电阻损失了流出能量的 2.6 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;2.30 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;16.09 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;2.6 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration.f08&quot;,&quot;value&quot;:&quot;8 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 8 kW 时，电池的可用能量可持续 2.00 h，送出 16.02 kWh；单体电阻损失了流出能量的 3.0 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;2.00 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;16.02 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;3.0 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration.f09&quot;,&quot;value&quot;:&quot;9 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 9 kW 时，电池的可用能量可持续 1.77 h，送出 15.96 kWh；单体电阻损失了流出能量的 3.4 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;1.77 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;15.96 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;3.4 %&quot;]]},{&quot;frame&quot;:&quot;re06-duration&quot;,&quot;value&quot;:&quot;10 kW&quot;,&quot;alt&quot;:&quot;要求直流母线处输出 10 kW 时，电池的可用能量可持续 1.60 h，送出 15.89 kWh；单体电阻损失了流出能量的 3.8 %。&quot;,&quot;readouts&quot;:[[&quot;持续时间&quot;,&quot;1.60 h&quot;],[&quot;送到直流母线的能量&quot;,&quot;15.89 kWh&quot;],[&quot;电阻损失的份额&quot;,&quot;3.8 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re06-duration.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re06-duration.zh-CN.svg" alt="十条荷电状态随时间下降的线，对应 1 到 10 千瓦的各个放电功率；功率最高的那条最先到达下限" loading="lazy"></picture></figure>

*图 2　电站电池的恒功率放电。在 AIPE 网站上可以改变功率。*

储能有能量 $$E$$ 和功率 $$P$$，这是两个独立的额定值。二者之比是持续时间，即储能在满功率下能用多久：

$$
t = \frac{E}{P}
$$

真正算数的是可用能量。电池只在荷电状态的两个限值之间工作，这里是 10 % 和 90 %，以保护单体。

功率也不是白来的。要求母线处输出 10 kW 时，电池工作在电流限值上：能用 1.60 h，电阻损失 3.8 % 的能量。

在 1 kW 下能用 16.5 h，电阻只损失 0.4 %。电阻上的损耗与电流的平方成正比，见[稳态等效电路：计入损耗的变比](/academy/power-electronics/steady-state-equivalent-circuit-and-efficiency-zh/)。

## 功率与持续时间的图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re06-map.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re06-map.zh-CN.svg" alt="一幅对数坐标图，持续时间从百分之一秒到一千万秒，功率从一百瓦到一吉瓦；电容器、飞轮、电池、抽水蓄能和氢五个带编号的方框自左向右排列，两个圆点标出电站的直流母线和电池" loading="lazy"></picture></figure>

*图 3　按功率和持续时间划分的各类储能：数量级，为假设值。*

各类储能最大的差别在持续时间。电容器和飞轮工作几秒到几分钟，电池几小时，抽水蓄能一夜，氢几周到几个月。这些方框是为这幅图假设的数量级，背后没有任何产品，也没有任何调查。

电站在这幅图上有两个储能。直流母线电容存有 320 J，在 10 kW 下只够 32 ms。

这个点在所有方框的左边：母线电容是为平滑开关纹波而选的，不是为了储能。电池能用 1.6 h，在图上靠右五个数量级。

循环的次数同样决定选哪一类。每天搬运富余电能的储能大约每天循环一次，单体要这样承受许多年。本课不对循环寿命建模。

## 按任务定大小

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re06-sizing.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re06-sizing.zh-CN.svg" alt="五根横条：收下全部富余所需的能量、电站电池的能量、最大富余、最大缺额和电站电池的功率" loading="lazy"></picture></figure>

*图 4　任务要求的和电站电池具备的。*

一项任务从两方面决定储能的大小。能量由面积决定：要收下这一天的全部富余并且不越过限值，电池的标称能量需要 35.3 kWh，这里计入了变换器，没有计入单体电阻。功率由峰值决定：充电看最大富余，放电看最大缺额。

电站的电池功率够，能量不够。它能收下富余的 58 %。其余的只能送入电网或者放弃，这是后面讲整个电站的课程的内容。

## 充放电效率

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-storage/re06-round-trip.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-storage/re06-round-trip.zh-CN.svg" alt="六根逐级缩短的横条，从取自直流母线的能量到回到直流母线的能量：充电时的变换器和单体电阻，不能返回的电荷，放电时的单体电阻和变换器" loading="lazy"></picture></figure>

*图 5　满功率下一次充放电循环中，每个环节之后剩下的能量。*

存入的能量要把每个环节走两遍。充放电效率是在同样两个荷电状态之间，返回的能量与取用的能量之比：

$$
\eta_{rt} = \frac{E_{out}}{E_{in}}
$$

它是各环节的乘积，见[能量、功率与效率：衡量一个电源能提供多少](/academy/renewable-energy/energy-power-and-conversion-efficiency-zh/)。在充电和放电都要求 10 kW 时，变换器每个方向通过 98.0 %，单体电阻充电时通过 96.7 %、放电时通过 96.2 %，电荷有 99.5 % 能返回。

## 算例

课程电站的电池。所有数值均为假设。

1. 128 个单体串联，标称电压 409.6 V。容量 50 Ah，即 20.5 kWh。
2. 在 10 % 和 90 % 之间使用，可用 16.4 kWh。
3. 电流限值 25 A，在标称电压下对应 10.2 kW。满功率下可用能量能用 1.6 h。
4. 满功率下一次充放电循环有 88.9 % 回到直流母线；功率为其十分之一时是 94.9 %。
5. 这一天的富余是 28.8 kWh。要全部收下，电池的标称能量需要 35.3 kWh。

这些是带假设参数的模型的结果，不是测量值。

## 动手试试

```sh
python labs/renewable-energy/re_storage_sizing.py
python labs/renewable-energy/re_storage_sizing.py --power 5000
```

脚本只需要 Python。它从 `plant_design.py` 取电池和这一天。

先预测：以一半的功率放电，电池能用的时间恰好是两倍、略长还是略短？

## 自测

1. 一个储能可用 12 kWh，最大输出 4 kW。它的持续时间是多少？
2. 一组标称 30 kWh 的电池在荷电状态 20 % 到 90 % 之间使用。可用能量是多少？
3. 一次充放电循环两次经过效率 97 % 的变换器，充电和放电各经过一次效率 95 % 的单体。充放电效率是多少？
4. 一天的富余是 18 kWh，峰值 6 kW。哪个数决定储能的能量，哪个决定功率？
5. 为什么同一组电池慢慢循环时，返回的能量份额更大？

<details markdown="1"><summary>答案</summary>

1. 12 kWh / 4 kW = 3 h。
2. 30 kWh 的 70 % = 21 kWh。
3. 0.97 × 0.95 × 0.95 × 0.97 = 0.849，约 85 %。
4. 18 kWh 决定能量，还要加上荷电状态的限值和损耗；6 kW 决定功率。
5. 单体电阻上的损耗与电流的平方成正比，而搬运的能量只与电流成正比。电流越小，损失的份额越小。

</details>

## AIPE 中的应用

AIPE 还没有确定储能大小的工具；这些数字以实验脚本为准。电池只在 [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py) 中定义一次，下一课把它展开成一个电路。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 10.626 — Electrochemical Energy Systems (Spring 2014), https://ocw.mit.edu/courses/10-626-electrochemical-energy-systems-spring-2014/
- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[从阵列到电网：系统结构与直流母线](/academy/renewable-energy/pv-inverter-architectures-zh/)。下一课：[把电池看成电路：开路电压、内阻与荷电状态](/academy/renewable-energy/battery-models-and-state-of-charge-zh/)。

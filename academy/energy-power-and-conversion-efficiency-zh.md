---
academic_references:
- mit-22-081j-2010
- mit-8-21-2009
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/energy-conversion/energy-power-and-conversion-efficiency.zh-CN.md
concept: energy-power-and-conversion-efficiency
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/energy-power-and-conversion-efficiency/
estimated_time: 40
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_energy_and_efficiency.py
labs:
- labs/renewable-energy/re_energy_and_efficiency.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: beginner
math: true
module: re.conversion
next_links:
- title: 组件、组串与遮挡
  url: /academy/renewable-energy/pv-modules-strings-and-partial-shading-zh/
permalink: /academy/renewable-energy/energy-power-and-conversion-efficiency-zh/
prerequisite_links:
- title: 物理量、单位与工程估算
  url: /academy/foundations/quantities-units-and-estimation-zh/
- title: 变化率、面积与一阶方程
  url: /academy/foundations/rates-areas-and-first-order-equations-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/energy-conversion/energy-power-and-conversion-efficiency.zh-CN.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: 1f17400cef437a6f6ef37c7ece40804bfbb91b1ead967696b2a774c3720c72c7
title: 能量、功率与效率：衡量一个电源能提供多少
track: energy-conversion
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/energy-power-and-conversion-efficiency/
  zh: /academy/renewable-energy/energy-power-and-conversion-efficiency-zh/
zh_url: /academy/renewable-energy/energy-power-and-conversion-efficiency-zh/
---

> 模块：`re.conversion` · 能量转换基础，第 1 课 · 难度：入门 · 建议用时：40 分钟 · 实验：`labs/renewable-energy/re_energy_and_efficiency.py`

光伏阵列和风力机按额定功率购买，而一个场址每时每刻消耗的是能量。本课给出把两者联系起来的几个数：一天的能量、容量系数，以及一条转换链的效率。

## 学完能做什么

- 由功率曲线计算一天的能量，并由此得到一个电源的满发小时数和容量系数。
- 估算阳光和风在每平方米上能提供多少功率。
- 把一条转换链上各环节的效率相乘，并找出最弱的一环。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-plant.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-plant.zh-CN.svg" alt="一幅单线图：光伏阵列、电池和风力机各自经一台变换器接到公共直流母线上；母线下方的逆变器通向交流母线，交流母线上接有本地负载和电网" loading="lazy"></picture></figure>

*图 1　课程电站：阵列、电池和风力机接在一条直流母线上，经一台逆变器并网。*

本课程的每一课都用这一座电站来计算。光伏阵列、电池和一台小型风力机各自经一台变换器接到公共直流母线上，一台逆变器把母线接到电网和本地负载。

它的所有参数都是有代表性的假设值，不对应任何产品，也不对应任何场址。时间序列来自一个合成日。辐照度、风速和负载都是写在电站设计文件里的关于时刻的公式，背后没有任何实测数据。

## 功率是速率，能量是它的面积

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re01-day&quot;,&quot;id&quot;:&quot;hour&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;一天中的时刻&quot;,&quot;default&quot;:11,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re01-day.f01&quot;,&quot;value&quot;:&quot;2 时&quot;,&quot;alt&quot;:&quot;2 时，阵列输出 0.00 kW，风力机输出 1.33 kW，负载消耗 2.40 kW。从零时起，阵列累计 0.0 kWh，风力机累计 3.5 kWh，负载累计消耗 4.9 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;0.0 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;3.5 kWh&quot;],[&quot;负载累计能量&quot;,&quot;4.9 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f02&quot;,&quot;value&quot;:&quot;4 时&quot;,&quot;alt&quot;:&quot;4 时，阵列输出 0.00 kW，风力机输出 0.38 kW，负载消耗 2.46 kW。从零时起，阵列累计 0.0 kWh，风力机累计 5.0 kWh，负载累计消耗 9.7 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;0.0 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;5.0 kWh&quot;],[&quot;负载累计能量&quot;,&quot;9.7 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f03&quot;,&quot;value&quot;:&quot;6 时&quot;,&quot;alt&quot;:&quot;6 时，阵列输出 0.00 kW，风力机输出 0.67 kW，负载消耗 4.23 kW。从零时起，阵列累计 0.0 kWh，风力机累计 6.1 kWh，负载累计消耗 15.6 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;0.0 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;6.1 kWh&quot;],[&quot;负载累计能量&quot;,&quot;15.6 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f04&quot;,&quot;value&quot;:&quot;8 时&quot;,&quot;alt&quot;:&quot;8 时，阵列输出 2.97 kW，风力机输出 0.13 kW，负载消耗 6.07 kW。从零时起，阵列累计 2.0 kWh，风力机累计 6.9 kWh，负载累计消耗 26.8 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;2.0 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;6.9 kWh&quot;],[&quot;负载累计能量&quot;,&quot;26.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f05&quot;,&quot;value&quot;:&quot;10 时&quot;,&quot;alt&quot;:&quot;10 时，阵列输出 6.51 kW，风力机输出 0.37 kW，负载消耗 2.86 kW。从零时起，阵列累计 11.3 kWh，风力机累计 7.2 kWh，负载累计消耗 35.9 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;11.3 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;7.2 kWh&quot;],[&quot;负载累计能量&quot;,&quot;35.9 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f06&quot;,&quot;value&quot;:&quot;12 时&quot;,&quot;alt&quot;:&quot;12 时，阵列输出 7.77 kW，风力机输出 0.37 kW，负载消耗 2.41 kW。从零时起，阵列累计 25.8 kWh，风力机累计 8.2 kWh，负载累计消耗 40.9 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;25.8 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;8.2 kWh&quot;],[&quot;负载累计能量&quot;,&quot;40.9 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f07&quot;,&quot;value&quot;:&quot;14 时&quot;,&quot;alt&quot;:&quot;14 时，阵列输出 6.37 kW，风力机输出 0.48 kW，负载消耗 2.55 kW。从零时起，阵列累计 40.6 kWh，风力机累计 8.8 kWh，负载累计消耗 45.8 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;40.6 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;8.8 kWh&quot;],[&quot;负载累计能量&quot;,&quot;45.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f08&quot;,&quot;value&quot;:&quot;16 时&quot;,&quot;alt&quot;:&quot;16 时，阵列输出 2.86 kW，风力机输出 1.55 kW，负载消耗 4.15 kW。从零时起，阵列累计 50.5 kWh，风力机累计 10.9 kWh，负载累计消耗 51.8 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;50.5 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;10.9 kWh&quot;],[&quot;负载累计能量&quot;,&quot;51.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f09&quot;,&quot;value&quot;:&quot;18 时&quot;,&quot;alt&quot;:&quot;18 时，阵列输出 0.00 kW，风力机输出 1.02 kW，负载消耗 8.40 kW。从零时起，阵列累计 53.1 kWh，风力机累计 13.4 kWh，负载累计消耗 63.7 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;53.1 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;13.4 kWh&quot;],[&quot;负载累计能量&quot;,&quot;63.7 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f10&quot;,&quot;value&quot;:&quot;20 时&quot;,&quot;alt&quot;:&quot;20 时，阵列输出 0.00 kW，风力机输出 2.62 kW，负载消耗 8.40 kW。从零时起，阵列累计 53.1 kWh，风力机累计 16.6 kWh，负载累计消耗 81.8 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;53.1 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;16.6 kWh&quot;],[&quot;负载累计能量&quot;,&quot;81.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day.f11&quot;,&quot;value&quot;:&quot;22 时&quot;,&quot;alt&quot;:&quot;22 时，阵列输出 0.00 kW，风力机输出 1.58 kW，负载消耗 4.15 kW。从零时起，阵列累计 53.1 kWh，风力机累计 21.4 kWh，负载累计消耗 94.8 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;53.1 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;21.4 kWh&quot;],[&quot;负载累计能量&quot;,&quot;94.8 kWh&quot;]]},{&quot;frame&quot;:&quot;re01-day&quot;,&quot;value&quot;:&quot;24 时&quot;,&quot;alt&quot;:&quot;24 时，阵列输出 0.00 kW，风力机输出 1.57 kW，负载消耗 2.55 kW。从零时起，阵列累计 53.1 kWh，风力机累计 24.1 kWh，负载累计消耗 101.2 kWh。&quot;,&quot;readouts&quot;:[[&quot;阵列累计能量&quot;,&quot;53.1 kWh&quot;],[&quot;风力机累计能量&quot;,&quot;24.1 kWh&quot;],[&quot;负载累计能量&quot;,&quot;101.2 kWh&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-day.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-day.zh-CN.svg" alt="一幅 24 小时的图，有三条曲线：阵列在正午最大，风力机在较低的水平上起伏，负载在早晨有一个小峰、傍晚有一个大峰；阵列和风力机曲线下的面积涂了阴影" loading="lazy"></picture></figure>

*图 2　合成日中阵列、风力机和负载的功率，以及到此刻累计的能量。在 AIPE 网站上可以改变时刻。*

功率 $$P$$ 表示能量传递得多快，单位是瓦。能量 $$E$$ 是已经传递的量，单位是瓦时：一千瓦保持一小时就是一千瓦时（kWh）。在功率随时间变化的图上，能量就是曲线下的面积：

$$
E = \int_0^{T} P(t)\,dt \approx \sum_k P_k\,\Delta t
$$

这里 $$T$$ 是所统计的时段，即一天。实验每刻钟（$$\Delta t$$）取一个采样值 $$P_k$$，把它们加起来，这就是[变化率、面积与一阶方程](/academy/foundations/rates-areas-and-first-order-equations-zh/)里的求和。

从曲线可以看出为什么必须把这两个量分开。在几个小时里，阵列的功率远高于另一个电源，而负载占的面积最大，因为它从不停歇。

## 满发小时数与容量系数

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-full-load.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-full-load.zh-CN.svg" alt="两幅 24 小时的图：阵列和风力机的功率曲线，各配一个高度等于额定功率、面积与曲线下面积相等的矩形" loading="lazy"></picture></figure>

*图 3　每个矩形的高度是额定功率，面积是全天的能量。*

电源很少在额定功率 $$P_{rated}$$ 下运行。满发小时数 $$t_{FL}$$ 表示它要按额定功率运行多久才能送出同样多的能量；容量系数 $$CF$$ 则是这段时间占整个时段 $$T$$ 的份额：

$$
t_{FL} = \frac{E}{P_{rated}}, \qquad CF = \frac{E}{P_{rated}\,T}
$$

容量系数属于某个场址、某个时段里的电源，而不只属于设备本身：不管硬件多好，太阳总要落山，风总会变小。即使在正午，阵列也达不到额定功率，因为额定值对应的是不发热的电池片，而且能量是在变换器之后的直流母线处统计的。

一个合成日只能说明这个概念。一年的数值要用一年的阳光和风来算。

## 资源能提供多少

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-resource.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-resource.zh-CN.svg" alt="一条每平方米风功率随风速变化的曲线，越来越陡；一条表示正午阳光的水平虚线，曲线在约十二米每秒处与它相交" loading="lazy"></picture></figure>

*图 4　每平方米的功率：风的功率随风速的变化，以及正午的阳光。*

阳光以单位面积上的功率到达，这就是辐照度 $$G$$。晴天正午，正对太阳的表面上大约有 1000 W/m²。密度为 $$\rho$$、速度为 $$v$$ 的空气，把它的动能带过所经过的每一平方米：

$$
p_{wind} = \tfrac{1}{2}\,\rho\,v^3
$$

风功率的一切都由这个三次方决定：风速快一倍，功率就是原来的八倍。在场址的平均风速 6 m/s 下，每平方米迎风面积上的风功率为 132 W，远小于充足的阳光，但它在夜里也可能有。风速变化时，平均功率比这个数高，因为三次方使大风的时段占的分量最重。

## 环节相乘

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/energy-conversion/re01-chain.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/energy-conversion/re01-chain.zh-CN.svg" alt="两组逐级缩短的水平条：从风到电网，经过风轮后只剩不到一半；从阵列端子到电网，各条都接近全长" loading="lazy"></picture></figure>

*图 5　一条链上每经过一个环节后剩下的份额。*

没有哪个变换器能把收到的功率全部送出去。效率 $$\eta$$ 是它送出的功率与取用的功率之比，沿着一条链，各环节的效率相乘：

$$
\eta = \eta_1\,\eta_2 \cdots \eta_n
$$

因此一条链不会比它最弱的一环更好。从风到电网，最弱的一环是风轮，它只能取走迎面而来的风功率的不到一半。这主要是物理规律，而不是做工问题：空气还得从风轮后面流走，所以没有哪个风轮能把功率全部取走。

电力电子环节各损失百分之几。

## 算例

课程电站的合成日。所有数值均为假设。

1. 阵列额定 8.84 kW，向直流母线送出 53.1 kWh：满发 6.0 h，容量系数 25.0 %。
2. 风力机额定 5 kW，送出 24.1 kWh：满发 4.8 h，容量系数 20.1 %。
3. 负载消耗 101.2 kWh。两个电源合计向直流母线送出 77.2 kWh，未计逆变器损耗时是它的 76.3 %，而且并不出现在负载需要的时刻。
4. 从风到电网：风轮 0.42、发电机和整流器 0.90、逆变器 0.988，相乘得 0.373。

以上是对一座假设的电站和一个合成日的计算，不是测量值。

## 动手试试

```sh
python labs/renewable-energy/re_energy_and_efficiency.py
python labs/renewable-energy/re_energy_and_efficiency.py --hour 12
python labs/renewable-energy/re_energy_and_efficiency.py --wind-speed 6
```

脚本只需要 Python。它的所有参数都取自[电站的设计文件](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py)，运行这个文件会打印整个设计。

先预测：到正午，负载是否已经消耗了它全天能量的一半？

## 自测

1. 一个额定 3 kW 的阵列一天送出 12 kWh。这一天它的满发小时数和容量系数各是多少？
2. 风速从 5 m/s 升到 10 m/s。每平方米的风功率增大到原来的多少倍？
3. 三个环节的效率分别是 0.95、0.90 和 0.60。整条链的效率是多少？先改进哪一环最值得？
4. 负载全天稳定消耗 2 kW。某个电源这一天送出 48 kWh，全部集中在正午前后。这个电源能满足负载吗？
5. 为什么即使硬件完美，阵列的容量系数也远小于 1？

<details markdown="1"><summary>答案</summary>

1. 12 kWh/3 kW = 满发 4 h；4 h/24 h = 16.7 %。
2. 2 × 2 × 2 = 8 倍：功率与风速的三次方成正比。
3. 0.95 × 0.90 × 0.60 = 0.513。效率为 0.60 的那一环：整条链不可能比它更好。
4. 按能量算可以：2 kW × 24 h = 48 kWh。按功率算不行：没有储能，负载在夜里得不到供电，电源在正午又有富余。
5. 额定值对应充足的阳光照在阵列上。夜里没有阳光，早晨、傍晚和有云时阳光较弱。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具计算一天的能量平衡；这些数以本实验为准。实验从别处取用的是电站本身：[`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py) 把课程电站的每个参数只写一次，其中的逆变器就是电力电子课程里那台 10 kW 逆变器，从[从直流到三相交流：两电平逆变桥](/academy/power-electronics/two-level-inverter-switching-states-zh/)开始讲起。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 8.21 — The Physics of Energy (Fall 2009), https://ocw.mit.edu/courses/8-21-the-physics-of-energy-fall-2009/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

下一课：[组件、组串与遮挡](/academy/renewable-energy/pv-modules-strings-and-partial-shading-zh/)。

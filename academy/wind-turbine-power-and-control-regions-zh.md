---
academic_references:
- mit-22-081j-2010
- mit-8-21-2009
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/wind-energy/wind-turbine-power-and-control-regions.zh-CN.md
concept: wind-turbine-power-and-control-regions
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/wind-turbine-power-and-control-regions/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_wind_turbine.py
labs:
- labs/renewable-energy/re_wind_turbine.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.wind
next_links:
- title: 风力发电机及其变换器
  url: /academy/renewable-energy/wind-generator-and-converter-concepts-zh/
permalink: /academy/renewable-energy/wind-turbine-power-and-control-regions-zh/
prerequisite_links:
- title: 能量、功率与效率：衡量一个电源能提供多少
  url: /academy/renewable-energy/energy-power-and-conversion-efficiency-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/wind-energy/wind-turbine-power-and-control-regions.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 602ef3d6a3e9c64ac1fe0a4c4ebf00c3861b7efa84dfc981075a9364ab4dc917
title: 风力机：风中的功率与功率曲线
track: wind-energy
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/wind-turbine-power-and-control-regions/
  zh: /academy/renewable-energy/wind-turbine-power-and-control-regions-zh/
zh_url: /academy/renewable-energy/wind-turbine-power-and-control-regions-zh/
---

> 模块：`re.wind` · 风力发电，第 1 课 · 难度：本科 · 建议用时：50 分钟 · 实验：`labs/renewable-energy/re_wind_turbine.py`

风的功率与风速的三次方成正比，所以风力机总是处在太少和太多之间。它的功率曲线同时回答了这两种情况：风小时能取多少取多少，风大时把多余的放掉。

## 学完能做什么

- 计算风通过风轮的功率，以及风力机能取走的份额和它的极限。
- 解释叶尖速比、为什么变速能让风能利用系数保持在最佳值，以及功率曲线各区段分别由什么来控制。
- 由风速分布计算一年的能量和容量系数。

## 核心图

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re09-curve&quot;,&quot;id&quot;:&quot;wind-speed&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;风速&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re09-curve.f01&quot;,&quot;value&quot;:&quot;2 m/s&quot;,&quot;alt&quot;:&quot;风速为 2 m/s 时，风力机处于区段“低于切入风速：风力机静止”。它向直流母线送出 0.00 kW，风轮转速 0 rpm，风能利用系数 0.000。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;0.00 kW&quot;],[&quot;风轮转速&quot;,&quot;0 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.000&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f02&quot;,&quot;value&quot;:&quot;4 m/s&quot;,&quot;alt&quot;:&quot;风速为 4 m/s 时，风力机处于区段“最佳叶尖速比：发电机转矩控制”。它向直流母线送出 0.25 kW，风轮转速 116 rpm，风能利用系数 0.420。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;0.25 kW&quot;],[&quot;风轮转速&quot;,&quot;116 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.420&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f03&quot;,&quot;value&quot;:&quot;6 m/s&quot;,&quot;alt&quot;:&quot;风速为 6 m/s 时，风力机处于区段“最佳叶尖速比：发电机转矩控制”。它向直流母线送出 0.83 kW，风轮转速 174 rpm，风能利用系数 0.420。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;0.83 kW&quot;],[&quot;风轮转速&quot;,&quot;174 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.420&quot;]]},{&quot;frame&quot;:&quot;re09-curve&quot;,&quot;value&quot;:&quot;8 m/s&quot;,&quot;alt&quot;:&quot;风速为 8 m/s 时，风力机处于区段“最佳叶尖速比：发电机转矩控制”。它向直流母线送出 1.97 kW，风轮转速 233 rpm，风能利用系数 0.420。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;1.97 kW&quot;],[&quot;风轮转速&quot;,&quot;233 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.420&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f05&quot;,&quot;value&quot;:&quot;10 m/s&quot;,&quot;alt&quot;:&quot;风速为 10 m/s 时，风力机处于区段“最佳叶尖速比：发电机转矩控制”。它向直流母线送出 3.85 kW，风轮转速 291 rpm，风能利用系数 0.420。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;3.85 kW&quot;],[&quot;风轮转速&quot;,&quot;291 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.420&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f06&quot;,&quot;value&quot;:&quot;12 m/s&quot;,&quot;alt&quot;:&quot;风速为 12 m/s 时，风力机处于区段“额定功率：叶片变桨”。它向直流母线送出 5.00 kW，风轮转速 317 rpm，风能利用系数 0.316。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;5.00 kW&quot;],[&quot;风轮转速&quot;,&quot;317 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.316&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f07&quot;,&quot;value&quot;:&quot;14 m/s&quot;,&quot;alt&quot;:&quot;风速为 14 m/s 时，风力机处于区段“额定功率：叶片变桨”。它向直流母线送出 5.00 kW，风轮转速 317 rpm，风能利用系数 0.199。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;5.00 kW&quot;],[&quot;风轮转速&quot;,&quot;317 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.199&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f08&quot;,&quot;value&quot;:&quot;16 m/s&quot;,&quot;alt&quot;:&quot;风速为 16 m/s 时，风力机处于区段“额定功率：叶片变桨”。它向直流母线送出 5.00 kW，风轮转速 317 rpm，风能利用系数 0.133。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;5.00 kW&quot;],[&quot;风轮转速&quot;,&quot;317 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.133&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f09&quot;,&quot;value&quot;:&quot;18 m/s&quot;,&quot;alt&quot;:&quot;风速为 18 m/s 时，风力机处于区段“额定功率：叶片变桨”。它向直流母线送出 5.00 kW，风轮转速 317 rpm，风能利用系数 0.094。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;5.00 kW&quot;],[&quot;风轮转速&quot;,&quot;317 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.094&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f10&quot;,&quot;value&quot;:&quot;20 m/s&quot;,&quot;alt&quot;:&quot;风速为 20 m/s 时，风力机处于区段“额定功率：叶片变桨”。它向直流母线送出 5.00 kW，风轮转速 317 rpm，风能利用系数 0.068。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;5.00 kW&quot;],[&quot;风轮转速&quot;,&quot;317 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.068&quot;]]},{&quot;frame&quot;:&quot;re09-curve.f11&quot;,&quot;value&quot;:&quot;22 m/s&quot;,&quot;alt&quot;:&quot;风速为 22 m/s 时，风力机处于区段“高于切出风速：风力机停机”。它向直流母线送出 0.00 kW，风轮转速 0 rpm，风能利用系数 0.000。&quot;,&quot;readouts&quot;:[[&quot;直流母线处的功率&quot;,&quot;0.00 kW&quot;],[&quot;风轮转速&quot;,&quot;0 rpm&quot;],[&quot;风能利用系数&quot;,&quot;0.000&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/wind-energy/re09-curve.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/wind-energy/re09-curve.zh-CN.svg" alt="两幅图：风力机的功率曲线，切入风速以下为零，按三次方上升到额定功率，保持到切出风速；以及风能利用系数随叶尖速比变化的曲线，有一个极大值；两幅图中各有一个圆点表示工作点" loading="lazy"></picture></figure>

*图 1　风力机的功率曲线和风能利用系数曲线，以及工作点。在 AIPE 网站上可以改变风速。*

功率曲线分三段。切入风速以下，风不值得利用，风力机静止。从切入风速到额定风速，风力机能取多少取多少。

再往上，发电机及其变换器已达额定值，风力机保持这个功率直到切出风速，然后为了自身安全而停机。

风力机就是课程电站的那一台，所有参数都是假设的。风能利用系数曲线是一条数值为假设的典型曲线。

## 风中的功率

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/wind-energy/re09-wind.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/wind-energy/re09-wind.zh-CN.svg" alt="四条随风速三次方上升的曲线，每一条都是上一条的固定份额：风通过风轮的功率、理想风轮的极限、轴上的功率和直流母线处的功率" loading="lazy"></picture></figure>

*图 2　从风通过风轮的功率到直流母线处的功率。*

密度为 $$\rho$$ 的空气以速度 $$v$$ 穿过风轮扫掠的面积 $$A$$ 时，带有的功率是

$$
P_{wind} = \tfrac{1}{2}\,\rho\,A\,v^3
$$

风轮不可能把它全部取走，因为交出全部动能的空气会停在风轮后面，把路堵住。风轮取走的份额就是风能利用系数 $$c_p$$。理想风轮最多只能达到 59.3 %；电站的风轮达到 0.42，是这个极限的 71 %。在轴之后，发电机和整流器按它们的效率 $$\eta$$ 把功率送出去：

$$
P = \eta\,c_p\,P_{wind}
$$

## 叶尖速比

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/wind-energy/re09-speed.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/wind-energy/re09-speed.zh-CN.svg" alt="额定风速以下功率随风速变化的两条曲线：变速的风轮，以及在它下方、转速保持在额定转速的风轮；两者在额定风速处相交" loading="lazy"></picture></figure>

*图 3　风轮变速和风轮保持一个转速时直流母线处的功率。*

叶片只有以合适的角度迎着气流才工作得好，而这个角度取决于叶尖相对于风运动得多快。设风轮的角速度为 $$\omega$$，半径为 $$R$$，叶尖速比为

$$
\lambda = \frac{\omega\,R}{v}
$$

风能利用系数在某一个 $$\lambda$$ 值处最大，如图 1 的下图所示。保持一个转速的风轮只在一种风速下取到这个值。

随风加速的风轮在每种风速下都能保持它，发电机后面的变换器正是为此而设：它的转矩决定转速。按场址一年的风计算，保持在额定转速的风轮只能送出 84.7 % 的能量。

## 三个区段

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/wind-energy/re09-regions.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/wind-energy/re09-regions.zh-CN.svg" alt="两幅随风速变化的图：风轮转速从切入风速到额定风速沿直线上升，此后保持不变；风能利用系数在额定风速以下保持不变，此后下降" loading="lazy"></picture></figure>

*图 4　风轮转速和风能利用系数随风速的变化。*

在切入风速和额定风速之间，起控制作用的是发电机的转矩。它让风轮转速跟着风速走，使 $$\lambda$$ 保持在最佳值、$$c_p$$ 保持在最大值。到了额定风速，功率已经达到发电机所能承受的值。

再往上，由叶片接管。叶片绕自身的轴转动，即变桨，使它们从风中取走的功率减少：风轮转速保持不变，功率保持在额定值，风能利用系数随风速增大而下降。

## 一年的风

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/wind-energy/re09-year.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/wind-energy/re09-year.zh-CN.svg" alt="两幅随风速变化的图：一年中各风速出现的小时数，峰值在约 5 米每秒处并带一条长尾；风力机在各风速下送出的能量，峰值在约 9 米每秒处" loading="lazy"></picture></figure>

*图 5　场址一年的风，以及一年的能量来自哪里。*

风力机一年能送出多少，取决于各种风速出现得多频繁。设风速的概率密度为 $$f(v)$$，平均功率为

$$
\bar P = \int_0^\infty P(v)\,f(v)\,dv
$$

容量系数就是 $$\bar P$$ 与额定功率之比。三次方使大风时段的分量远远超过它们的时间占比。

在电站的场址上，风力机有 7.4 % 的时间处于额定功率，却从中得到 28 % 的能量。平均功率是平均风速下功率的 1.6 倍。这里用的分布是假设的，不是实测的：风速围绕平均值的分布取风能计算中常用的形状，形状系数为 2。

## 算例

课程电站的风力机。所有数值均为假设。

1. 直径 4.6 m 的风轮扫掠 16.62 m²。8 m/s 的风带过它的功率是 5.2 kW。
2. 风能利用系数为 0.42 时，轴上得到 2.19 kW，发电机和整流器送出其中的 90 %：直流母线处为 1.97 kW，转速 233 rpm。
3. 额定功率 5 kW 在 10.9 m/s、317 rpm 时达到，并保持到 20 m/s。
4. 平均风速为 6 m/s 时，平均功率是 1.33 kW：容量系数 26.6 %，一年 11.6 MWh。

以上是对一台假设的风力机和一个假设的风速分布的计算，不是测量值。

## 动手试试

```sh
python labs/renewable-energy/re_wind_turbine.py
python labs/renewable-energy/re_wind_turbine.py --wind-speed 6
python labs/renewable-energy/re_wind_turbine.py --wind-speed 14
```

脚本只需要 Python。风轮、各个风速和场址的风都取自 `plant_design.py`。

先预测：风速是 14 m/s 而不是 8 m/s。风轮转速、功率和风能利用系数中，哪些变了？朝哪个方向变？

## 自测

1. 风轮直径加倍。通过它的风功率增大到原来的多少倍？
2. 风速从 5 m/s 升到 6 m/s。风的功率增大到原来的多少倍？
3. 半径 2.3 m 的风轮要在 6 m/s 的风中以叶尖速比 7 工作。它必须转多快？
4. 为什么风力机在额定风速以上不把风能利用系数保持在最大值？
5. 额定 5 kW 的风力机一年送出 11.6 MWh。它的容量系数是多少？

<details markdown="1"><summary>答案</summary>

1. 4 倍：扫掠面积与直径的平方成正比。
2. 1.2 × 1.2 × 1.2 = 1.73 倍。
3. $$\omega = \lambda v/R$$ = 7 × 6 m/s/2.3 m = 18.3 rad/s，即 174 rpm。
4. 否则功率会继续随风速的三次方上升，超出发电机、变换器和结构的设计能力。多余的功率必须留在风里。
5. 11.6 MWh/(5 kW × 8760 h) = 26.5 %。算例中是 26.6 %，因为它没有先把能量取整。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具对风力机建模；这些数以本实验为准。功率曲线就是 `plant_design.py` 里的函数 `wind_power`，本课程后面的每一课都用它来计算电站的风力机。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 8.21 — The Physics of Energy (Fall 2009), https://ocw.mit.edu/courses/8-21-the-physics-of-energy-fall-2009/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[电池管理：限值、均衡与充电](/academy/renewable-energy/battery-management-and-charging-zh/)。下一课：[风力发电机及其变换器](/academy/renewable-energy/wind-generator-and-converter-concepts-zh/)。

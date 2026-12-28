---
academic_references:
- mit-2-627-2013
- mit-ec-s07-2004
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/solar-photovoltaics/solar-resource-and-array-yield.zh-CN.md
concept: solar-resource-and-array-yield
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/solar-resource-and-array-yield/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_array_yield.py
labs:
- labs/renewable-energy/re_array_yield.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.pv-systems
next_links:
- title: 从阵列到电网：系统结构与直流母线
  url: /academy/renewable-energy/pv-inverter-architectures-zh/
permalink: /academy/renewable-energy/solar-resource-and-array-yield-zh/
prerequisite_links:
- title: 组件、组串与遮挡
  url: /academy/renewable-energy/pv-modules-strings-and-partial-shading-zh/
- title: 能量、功率与效率：衡量一个电源能提供多少
  url: /academy/renewable-energy/energy-power-and-conversion-efficiency-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/solar-photovoltaics/solar-resource-and-array-yield.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: dda03ecbe5091daf215f84d06c1f8f28b10dd36c20db505a60d391dd72f0c1d5
title: 阵列上的阳光：资源、温度与发电量
track: solar-photovoltaics
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/solar-resource-and-array-yield/
  zh: /academy/renewable-energy/solar-resource-and-array-yield-zh/
zh_url: /academy/renewable-energy/solar-resource-and-array-yield-zh/
---

> 模块：`re.pv-systems` · 光伏系统、逆变器与并网接口，第 1 课 · 难度：本科 · 建议用时：45 分钟 · 实验：`labs/renewable-energy/re_array_yield.py`

阵列的额定值说的是：在标准阳光下、电池片不热时它能输出多少。一天里这两个条件都维持不了多久。本课计算一天实际能得到多少：这一天带来多少日照，电池片发热和变换器拿走多少，以及用一个比值把这些概括起来。

## 学完能做什么

- 说出倾角、朝向和季节怎样改变阵列接收到的辐照度。
- 由辐照度曲线和阵列的额定功率计算一天的能量，用峰值日照小时数表示。
- 用性能比修正电池片温度和沿途的损耗，并说出实际的发电量估算还需要哪些合成日所没有的东西。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-yield.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-yield.zh-CN.svg" alt="五根自上而下逐渐缩短的水平条：按额定功率和全天日照计算的能量、电池片不热时的能量、电池片发热时阵列端子处的能量、直流母线处的能量和电网处的能量" loading="lazy"></picture></figure>

*图 1　合成日中阵列的能量：从按额定功率计算的数值一直到电网。*

最上面一条只是一个参考量，它并不真的存在于任何地方：阵列的额定功率乘以全天的日照。下面每一条都是再考虑一个因素之后剩下的能量。最大的一步是电池片的温度。

每个数都来自课程电站和它的合成日。辐照度是阵列平面上关于时刻的公式，背后没有场址、没有日期，也没有实测数据；所有参数都是假设的。

## 平面与太阳

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-angle.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-angle.zh-CN.svg" alt="平面接收到的直射光份额随光线与法线夹角变化的曲线：从 100 % 开始，先缓慢下降，然后加快，到 90 度时为零" loading="lazy"></picture></figure>

*图 2　平面接收到的直射光份额随入射角的变化。*

辐照度为 $$G_{beam}$$ 的光束以与法线成 $$\theta$$ 的角度照到平面上时，被摊到更大的面积上：

$$
G_{plane} = G_{beam}\,\cos\theta
$$

夹角为 30° 时，平面仍接收到光束的 86.6 %；60° 时只有 50.0 %。倾角和朝向决定了 $$\theta$$ 在一天和一年里怎样变化。陡的阵列正对冬季较低的太阳，平的阵列正对夏季较高的太阳；朝东的阵列在上午输出最多。

季节还有两个作用：它决定白天的长短，而且太阳低时光线要穿过更厚的空气。被天空和云散射的光来自各个方向，所以即使平面背着太阳，也能接收到一些。

## 峰值日照小时数

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-sun.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-sun.zh-CN.svg" alt="阵列平面上辐照度的 24 小时曲线：6 时开始上升，正午达到 1000 瓦每平方米，18 时降到零；另有一个高度为 1000 瓦每平方米、面积相同的矩形" loading="lazy"></picture></figure>

*图 3　合成日的辐照度，以及标准辐照度下面积相等的矩形。*

一天的日照是辐照度曲线下的面积，即辐照量 $$H$$，单位 kWh/m²。把它除以标准辐照度 $$G_{STC}$$（1000 W/m²），得到的是一段时间：带来同样能量所需的标准日照小时数。阵列的额定功率 $$P_{rated}$$ 正是它在这个辐照度下的功率，所以它会送出

$$
E_{ref} = P_{rated}\,\frac{H}{G_{STC}}
$$

这就是[能量、功率与效率](/academy/renewable-energy/energy-power-and-conversion-efficiency-zh/)里满发小时数的思路，只是这里用在太阳上，而不是用在电源上。

## 发热的电池片

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-temperature.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-temperature.zh-CN.svg" alt="两条温度的 24 小时曲线：缓慢起伏的环境温度；电池片温度夜里与它相同，白天远高于它" loading="lazy"></picture></figure>

*图 4　合成日中的环境温度和电池片温度。*

阳光下的电池片把吸收的光大部分变成了热。在电站里，电池片温度取为环境温度 $$T_a$$ 加上一个与辐照度成正比的温升：

$$
T_{cell} = T_a + c\,G
$$

其中 $$c$$ 的取值使 1000 W/m² 让电池片升温 30 K。电池片热了，电压就降低，[组件、组串与遮挡](/academy/renewable-energy/pv-modules-strings-and-partial-shading-zh/)已经在组串上说明了这一点；这个阵列的功率每升高一开尔文下降 0.41 %。太阳最强的时候，阵列也正好最热。

## 性能比

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re04-cloud&quot;,&quot;id&quot;:&quot;cloud-share&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;云透过的辐照度份额&quot;,&quot;default&quot;:9,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re04-cloud.f01&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;云透过 10 % 的辐照度时，全天日照为 5.57 kWh/m²，阵列向直流母线送出 44.2 kWh，性能比为 0.899。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;5.57 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;44.2 kWh&quot;],[&quot;性能比&quot;,&quot;0.899&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f02&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;云透过 20 % 的辐照度时，全天日照为 5.69 kWh/m²，阵列向直流母线送出 45.3 kWh，性能比为 0.900。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;5.69 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;45.3 kWh&quot;],[&quot;性能比&quot;,&quot;0.900&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f03&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;云透过 30 % 的辐照度时，全天日照为 5.81 kWh/m²，阵列向直流母线送出 46.3 kWh，性能比为 0.901。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;5.81 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;46.3 kWh&quot;],[&quot;性能比&quot;,&quot;0.901&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f04&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;云透过 40 % 的辐照度时，全天日照为 5.94 kWh/m²，阵列向直流母线送出 47.3 kWh，性能比为 0.902。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;5.94 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;47.3 kWh&quot;],[&quot;性能比&quot;,&quot;0.902&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f05&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;云透过 50 % 的辐照度时，全天日照为 6.06 kWh/m²，阵列向直流母线送出 48.4 kWh，性能比为 0.903。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;6.06 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;48.4 kWh&quot;],[&quot;性能比&quot;,&quot;0.903&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f06&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;云透过 60 % 的辐照度时，全天日照为 6.18 kWh/m²，阵列向直流母线送出 49.4 kWh，性能比为 0.903。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;6.18 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;49.4 kWh&quot;],[&quot;性能比&quot;,&quot;0.903&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f07&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;云透过 70 % 的辐照度时，全天日照为 6.31 kWh/m²，阵列向直流母线送出 50.3 kWh，性能比为 0.903。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;6.31 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;50.3 kWh&quot;],[&quot;性能比&quot;,&quot;0.903&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f08&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;云透过 80 % 的辐照度时，全天日照为 6.43 kWh/m²，阵列向直流母线送出 51.3 kWh，性能比为 0.902。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;6.43 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;51.3 kWh&quot;],[&quot;性能比&quot;,&quot;0.902&quot;]]},{&quot;frame&quot;:&quot;re04-cloud.f09&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;云透过 90 % 的辐照度时，全天日照为 6.55 kWh/m²，阵列向直流母线送出 52.2 kWh，性能比为 0.901。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;6.55 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;52.2 kWh&quot;],[&quot;性能比&quot;,&quot;0.901&quot;]]},{&quot;frame&quot;:&quot;re04-cloud&quot;,&quot;value&quot;:&quot;100 %&quot;,&quot;alt&quot;:&quot;云透过 100 % 的辐照度时，全天日照为 6.68 kWh/m²，阵列向直流母线送出 53.1 kWh，性能比为 0.899。&quot;,&quot;readouts&quot;:[[&quot;全天日照&quot;,&quot;6.68 kWh/m²&quot;],[&quot;直流母线处的能量&quot;,&quot;53.1 kWh&quot;],[&quot;性能比&quot;,&quot;0.899&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/solar-photovoltaics/re04-cloud.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/solar-photovoltaics/re04-cloud.zh-CN.svg" alt="直流母线处阵列功率的 24 小时曲线，位于按额定功率计算的虚线之下；13 时到 14 时半之间的色带表示云" loading="lazy"></picture></figure>

*图 5　直流母线处的功率与按额定功率计算的功率。在 AIPE 网站上可以改变云透过的辐照度份额。*

性能比 $$PR$$ 把实际送出的能量与参考量相比。这里两者都取在直流母线处：

$$
PR = \frac{E}{E_{ref}}
$$

它把太阳排除在外，只留下系统怎样利用阳光，所以云遮去一天中的一部分时，它几乎不变。实际阵列的发电量估算需要的比这一天多：场址上多年实测的辐照度（在阵列平面上测得或换算到阵列平面），连同它的光谱和散射份额；小角度入射时的反射、积灰、遮挡和线路损耗；以及组件的老化。

## 算例

课程电站的阵列和它的合成日。所有数值均为假设。

1. 全天的辐照度累计为 6.68 kWh/m²：相当于 6.68 h 的标准日照。按额定功率 8.84 kW 计算，阵列会送出 59.0 kWh。
2. 电池片最热时达到 50.2 °C，此时气温为 20.6 °C，阵列输出额定功率的 88.4 %，其中也包含那一时刻辐照度略低的影响。
3. 全天里电池片发热损失 4.2 kWh，早晚的弱光损失 0.7 kWh：阵列端子处为 54.2 kWh。
4. 变换器送出其中的 98 %，直流母线处为 53.1 kWh。性能比为 0.90。
5. 有设计中那片透过 35 % 的云时，这一天送出 46.8 kWh。

以上是对一个假设的阵列和一个合成日的计算，不是测量值。

## 动手试试

```sh
python labs/renewable-energy/re_array_yield.py
python labs/renewable-energy/re_array_yield.py --cloud-share 0.35
python labs/renewable-energy/re_array_yield.py --cloud-share 0.1
```

脚本只需要 Python。阵列、电池片温度的规律和合成日都取自 `plant_design.py`。

先预测：云只透过十分之一的辐照度。这一天的性能比会随能量一起下降吗？

## 自测

1. 某一天给一个额定 4 kW、性能比 0.85 的阵列带来 5.2 kWh/m²。它送出多少能量？
2. 气温 30 °C，辐照度 800 W/m²。每 1000 W/m² 升温 30 K 的电池片有多热？
3. 这个阵列的功率每开尔文下降 0.4 %。在这个电池片温度下，它比 25 °C 时低多少？
4. 直射光以与法线成 45° 的角度照到平面上。平面接收到光束的多少？
5. 为什么不能把合成日的能量乘以 365 来估算一年？

<details markdown="1"><summary>答案</summary>

1. 5.2 h × 4 kW × 0.85 = 17.7 kWh。
2. 30 °C + 0.8 × 30 K = 54 °C。
3. 54 °C − 25 °C = 29 K，29 × 0.4 % = 11.6 %。
4. 45° 的余弦，即 70.7 %。
5. 这一天只是一个形状人为设定的晴天。一年里有长短不同的白天、高低不同的太阳，还有云和寒冷，这些都不在一天里。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具估算发电量；这些数以本实验为准。它的合成日和温度规律取自 [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py)，这样本课程后面的每一课对同一天算出的能量都相同。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 2.627 — Fundamentals of Photovoltaics (Fall 2013), https://ocw.mit.edu/courses/2-627-fundamentals-of-photovoltaics-fall-2013/
- MIT EC.S07 — Photovoltaic Solar Energy Systems (Fall 2004), https://ocw.mit.edu/courses/ec-s07-photovoltaic-solar-energy-systems-fall-2004/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[最大功率点跟踪：变换器如何找到并守住最大功率点](/academy/renewable-energy/maximum-power-point-tracking-zh/)。下一课：[从阵列到电网：系统结构与直流母线](/academy/renewable-energy/pv-inverter-architectures-zh/)。

---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/isolated-and-resonant/soft-switching-zvs-and-zcs.zh-CN.md
concept: soft-switching-zvs-and-zcs
covers: []
domain: power-electronics
en_url: /academy/power-electronics/soft-switching-zvs-and-zcs/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/soft_switching.py
labs:
- labs/power-electronics/soft_switching.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.resonant
next_links:
- title: LLC 增益曲线基础
  url: /academy/power-electronics/llc-gain-curve-fundamentals-zh/
permalink: /academy/power-electronics/soft-switching-zvs-and-zcs-zh/
prerequisite_links:
- title: 导通损耗与开关损耗的估算
  url: /academy/power-electronics/conduction-and-switching-loss-estimation-zh/
render_with_liquid: false
source_path: curriculum/power-electronics/isolated-and-resonant/soft-switching-zvs-and-zcs.zh-CN.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 46cc142f4ea2b1b78af5706ba6140f74f446204027390eac8f411febd09b6101
title: 软开关：零电压开关与零电流开关
track: isolated-and-resonant
translation_status: machine-translation
translations:
  en: /academy/power-electronics/soft-switching-zvs-and-zcs/
  zh: /academy/power-electronics/soft-switching-zvs-and-zcs-zh/
zh_url: /academy/power-electronics/soft-switching-zvs-and-zcs-zh/
---

> 模块：`pe.resonant` · 谐振与软开关变换器，第 1 课 · 难度：本科 · 建议用时：50 分钟 · 实验：`labs/power-electronics/soft_switching.py`

开关两端还有全电压时就开通，每开关一次都要烧掉一份能量。让电路里的电流先把这个电压降到零，这一次开关就不花任何代价。

## 学完能做什么

- 说出什么是零电压开关和零电流开关，以及它们各自消除哪一种损耗。
- 求出桥臂必须转移的电荷，以及给定的电流转移它需要多长时间。
- 写出零电压开关的能量条件，并对一个桥臂进行校核。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-leg.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-leg.zh-CN.svg" alt="一个电路：两只开关串联跨接在直流母线上，各带二极管和输出电容，中点接一只电感，电感电流流入中点" loading="lazy"></picture></figure>

*图 1　桥臂、两只开关的输出电容和中点处的电感。*

每只开关都有输出电容，即图 1 中的 $$C_{oss}$$。开关阻断时，这只电容充电到母线电压。硬开关时（见[导通损耗与开关损耗的估算](/academy/power-electronics/conduction-and-switching-loss-estimation-zh/)），开关顶着这个电压开通，电压还很高的时候，沟道里就流过负载电流和两只电容的电荷。

软开关把顺序倒过来。下面的开关先关断，在一段很短的死区时间里没有沟道导通。

流入中点的电流这时给下面的电容充电，给上面的电容放电，直到上面开关的二极管导通。此时上面的开关两端没有电压，再让它开通：这就是零电压开关（ZVS）。

## 必须转移的电荷

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-charge.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-charge.zh-CN.svg" alt="随电压变化的两幅图：输出电容在零附近很大，随后陡降；电荷起初上升很快，随后变慢" loading="lazy"></picture></figure>

*图 2　代表性 MOSFET 的输出电容和电荷随电压的变化。*

功率 MOSFET 的输出电容不是常数：低电压下比母线电压下大许多倍。所以要看的是这只电容在母线电压 $$V_{dc}$$ 下储存的电荷 $$Q_{oss}$$。一只电容要放空，另一只要充满，所以电流必须转移

$$
Q = 2\,Q_{oss}(V_{dc})
$$

## 电流要够大，时间要够长

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;z1-transition&quot;,&quot;id&quot;:&quot;current&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;电感电流&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;z1-transition.f01&quot;,&quot;value&quot;:&quot;2 A&quot;,&quot;alt&quot;:&quot;电感电流 2 A：电压在 107 ns 后停下，离另一条母线还差 458 V，在这一瞬间开通损耗 33.99 微焦。&quot;,&quot;readouts&quot;:[[&quot;剩余电压&quot;,&quot;458 V&quot;],[&quot;电压停止上升的时刻&quot;,&quot;107 ns&quot;],[&quot;此刻开通的损耗&quot;,&quot;33.99 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f02&quot;,&quot;value&quot;:&quot;3 A&quot;,&quot;alt&quot;:&quot;电感电流 3 A：电压在 100 ns 后停下，离另一条母线还差 269 V，在这一瞬间开通损耗 13.20 微焦。&quot;,&quot;readouts&quot;:[[&quot;剩余电压&quot;,&quot;269 V&quot;],[&quot;电压停止上升的时刻&quot;,&quot;100 ns&quot;],[&quot;此刻开通的损耗&quot;,&quot;13.20 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f03&quot;,&quot;value&quot;:&quot;4 A&quot;,&quot;alt&quot;:&quot;电感电流 4 A：电压在 98 ns 后停下，离另一条母线还差 105 V，在这一瞬间开通损耗 2.74 微焦。&quot;,&quot;readouts&quot;:[[&quot;剩余电压&quot;,&quot;105 V&quot;],[&quot;电压停止上升的时刻&quot;,&quot;98 ns&quot;],[&quot;此刻开通的损耗&quot;,&quot;2.74 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f04&quot;,&quot;value&quot;:&quot;5 A&quot;,&quot;alt&quot;:&quot;电感电流 5 A：电压在 98 ns 后停下，离另一条母线还差 4 V，在这一瞬间开通损耗 0.01 微焦。&quot;,&quot;readouts&quot;:[[&quot;剩余电压&quot;,&quot;4 V&quot;],[&quot;电压停止上升的时刻&quot;,&quot;98 ns&quot;],[&quot;此刻开通的损耗&quot;,&quot;0.01 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f05&quot;,&quot;value&quot;:&quot;6 A&quot;,&quot;alt&quot;:&quot;电感电流 6 A：电压在 64 ns 后到达另一条母线，开通时没有损耗。&quot;,&quot;readouts&quot;:[[&quot;剩余电压&quot;,&quot;0 V&quot;],[&quot;电压停止上升的时刻&quot;,&quot;64 ns&quot;],[&quot;此刻开通的损耗&quot;,&quot;0.00 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition&quot;,&quot;value&quot;:&quot;8 A&quot;,&quot;alt&quot;:&quot;电感电流 8 A：电压在 44 ns 后到达另一条母线，开通时没有损耗。&quot;,&quot;readouts&quot;:[[&quot;剩余电压&quot;,&quot;0 V&quot;],[&quot;电压停止上升的时刻&quot;,&quot;44 ns&quot;],[&quot;此刻开通的损耗&quot;,&quot;0.00 μJ&quot;]]},{&quot;frame&quot;:&quot;z1-transition.f07&quot;,&quot;value&quot;:&quot;12 A&quot;,&quot;alt&quot;:&quot;电感电流 12 A：电压在 28 ns 后到达另一条母线，开通时没有损耗。&quot;,&quot;readouts&quot;:[[&quot;剩余电压&quot;,&quot;0 V&quot;],[&quot;电压停止上升的时刻&quot;,&quot;28 ns&quot;],[&quot;此刻开通的损耗&quot;,&quot;0.00 μJ&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-transition.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-transition.zh-CN.svg" alt="下面开关两端的电压随时间的变化：从零开始，先慢、后陡、再慢地上升，在标出死区结束的第二条虚线之前到达表示母线电压的虚线" loading="lazy"></picture></figure>

*图 3　下面的开关关断以后它两端的电压。在 AIPE 网站上可以改变电感电流。*

在换流过程中保持不变的电流 $$I$$ 转移这些电荷所需的时间为

$$
t = \frac{2\,Q_{oss}(V_{dc})}{I}
$$

死区时间至少要这么长。开关的那一瞬间，电流的方向必须对：下面的开关关断时流入中点，上面的开关关断时流出中点。电流也不能太小，否则电压还没到位，死区就结束了。

给感性负载供电的桥臂，两个开关沿里只有一个满足第一个条件。为软开关而设计的变换器会调整电流的波形，使它在两个开关沿上方向都对。

## 能量条件

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-condition.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-condition.zh-CN.svg" alt="双对数坐标上一条下降的直线：最小电感电流随电感量的变化，本课的电感处有一个标记点" loading="lazy"></picture></figure>

*图 4　实现零电压开关所需的最小电感电流随电感量的变化。*

电流常常来自一只小电感，例如变压器的漏感，而且在换流过程中不断下降。这时电感 $$L$$ 必须存有足够整个换流过程使用的能量。设电感的另一端接在中点出发的那条母线上，这里是下母线。一只电容的能量转给了另一只；需要电感提供的，是把一只开关的电荷推回母线的那部分：

$$
\tfrac{1}{2}\,L\,I^2 \ge Q_{oss}(V_{dc})\,V_{dc}
$$

能量不够，电压就到不了母线，半途回落。开关于是顶着剩下的电压开通。软开关变换器在轻载时常常失去软开关，原因就在这里。

## 省下了什么

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-loss.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-loss.zh-CN.svg" alt="每次开关能量的四根柱：硬开通、其中的电容部分、零电压开通（为零）和关断" loading="lazy"></picture></figure>

*图 5　硬开关和软开关时每次开关在沟道中损耗的能量。*

零电压开关把开通损耗完全去掉，也没有反向恢复：对管的二极管此时并不导通，没有二极管被强迫关断。关断损耗还在；实际电路里电容会使关断变缓，本课的实验没有计入这一点。

开通损耗中的电容部分在任何负载电流下都一样。折算成功率，它与开关频率成正比，所以开关频率越高，软开关越要紧。

## 零电流开关

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/soft-switching/z1-zero-current.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/soft-switching/z1-zero-current.zh-CN.svg" alt="每次开关能量的三根柱：带拖尾的 IGBT 关断、PiN 二极管的反向恢复，以及 MOSFET 的关断" loading="lazy"></picture></figure>

*图 6　零电流开关可以避免的每次开关能量。*

软开关的另一种做法，是等流过开关的电流自己降到零，再把它关断：这就是零电流开关（ZCS）。它适合损耗主要在关断上的器件。IGBT 关断后留下一段拖尾电流，见[功率 MOSFET 与 IGBT 的内部结构](/academy/power-electronics/mosfet-and-igbt-structure-zh/)；二极管的电流缓慢降过零时，剩下需要恢复的电荷也很少。

ZCS 消除不了开通时的电容损耗，所以高频下的 MOSFET 从 ZVS 得到的好处更大。

## 算例

前面各课逆变器的桥臂，母线 800 V，代表性 MOSFET，电感 10 μH，死区时间 150 ns。器件参数是假设的，不代表任何产品。

1. 电荷：每只开关在母线电压下储存 163 nC，所以要转移 325 nC。
2. 恒定电流、瞬间关断：22.7 A 的负载电流用 14 ns 转移完；按这个死区时间，电流至少要 2.2 A。
3. 能量：电感必须提供 130 μJ，为此需要 5.1 A。
4. 电感电流为 8 A 时，电压在 44 ns 后到达母线。电流为 4 A 时，还差 105 V 就停下并回落。
5. 在负载电流下硬开通一次损耗 0.61 mJ。

以上是参数为假设值的模型结果，不是测量值。这里设电感的另一端接在中点出发的那条母线上；有帮助换流的电源时，所需的电流更小。

## 动手试试

```sh
python labs/power-electronics/soft_switching.py
python labs/power-electronics/soft_switching.py --current 4
python labs/power-electronics/soft_switching.py --inductance 50e-6
```

脚本只需要 Python，不使用任何 AIPE 工具。它用随电压变化的电容对换流过程积分，并用它核对能量条件。

先预测：电感是 50 μH 而不是 10 μH。最小电流上升还是下降，变为原来的多少倍？

## 自测

1. 桥臂的每只开关在母线电压下储存 100 nC。一次换流中电流要转移多少电荷？
2. 用 4 A 的恒定电流来转移。换流需要多长时间？
3. 母线电压为 400 V，电感为 20 μH。多大的电流满足能量条件？
4. 沿用第 1、3 题的数据，开关频率 100 kHz，每个周期硬开通一次。开通损耗中的电容部分折合多少功率？
5. 为什么软开关变换器在轻载时常常失去软开关？

<details markdown="1"><summary>答案</summary>

1. 一只开关电荷的两倍：200 nC。
2. 200 nC/4 A = 50 ns。
3. 电感必须存有 100 nC × 400 V = 40 μJ。所需电流是 2 × 40 μJ/20 μH 的平方根，即 2.0 A。
4. 每只每周期硬开通一次的开关：40 μJ × 100 kHz = 4.0 W。
5. 换流所需的能量来自开关那一瞬间的电感电流，而这个电流随负载减小。要转移的电荷却不变。负载低到一定程度，能量就不够了，电压到不了母线。

</details>

## AIPE 中的应用

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/tree/v0.6.0) 为双有源桥建了模型，并对每个全桥给出其电流方向是否符合零电压开关的要求。按 v0.6.0 版阅读所见，它的文档说明这只是必要条件；其中没有找到本课这样的电荷校核或能量校核。编写本课时阅读了 v0.6.0 版，没有运行；本课的实验不使用任何 AIPE 工具。

AIPE 网站上的文章[LLC 谐振变换器：从增益曲线到软开关](https://aipel.co.uk/zh/resources/blog/llc-resonant-converter/)介绍了一种围绕软开关构成的变换器。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- R. W. Erickson, D. Maksimović, *Fundamentals of Power Electronics*, 第 3 版, Springer, 2020：谐振变换和软开关各章。
- N. Mohan, T. M. Undeland, W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 第 3 版, Wiley, 2003：谐振变换器与零电压、零电流开关一章。
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[双有源桥基础](/academy/power-electronics/dual-active-bridge-fundamentals-zh/)。下一课：[LLC 增益曲线基础](/academy/power-electronics/llc-gain-curve-fundamentals-zh/)。

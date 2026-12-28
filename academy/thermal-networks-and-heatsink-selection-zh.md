---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/losses-and-thermal/thermal-networks-and-heatsink-selection.zh-CN.md
concept: thermal-networks-and-heatsink-selection
covers: []
domain: power-electronics
en_url: /academy/power-electronics/thermal-networks-and-heatsink-selection/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/thermal_chain.py
labs:
- labs/power-electronics/thermal_chain.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.thermal
next_links:
- title: 瞬态热设计
  url: /academy/power-electronics/transient-thermal-design-zh/
permalink: /academy/power-electronics/thermal-networks-and-heatsink-selection-zh/
prerequisite_links:
- title: 导通损耗与开关损耗的估算
  url: /academy/power-electronics/conduction-and-switching-loss-estimation-zh/
render_with_liquid: false
source_path: curriculum/power-electronics/losses-and-thermal/thermal-networks-and-heatsink-selection.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 2e74e31786e22c9f9d58adbb7cb0373631dbb94fae72ed557bf3488708280368
title: 热网络与散热器选型
track: losses-and-thermal
translation_status: machine-translation
translations:
  en: /academy/power-electronics/thermal-networks-and-heatsink-selection/
  zh: /academy/power-electronics/thermal-networks-and-heatsink-selection-zh/
zh_url: /academy/power-electronics/thermal-networks-and-heatsink-selection-zh/
---

<p class="academy-lesson-position">第 1 课（共 3 课）· 热管理</p>

损耗以热的形式离开器件，热量走的路径决定了结温有多高。本课把这条路径当作电路来读，并选出散热器。

## 学完能做什么

- 由热阻链计算结温、壳温和散热器温度。
- 正确处理多只器件共用一个散热器的情况。
- 选出能把结温保持在上限以内的最大散热器热阻。

## 核心图

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;t3-ladder&quot;,&quot;id&quot;:&quot;sink-resistance&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;散热器热阻&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;t3-ladder.f01&quot;,&quot;value&quot;:&quot;0.6 K/W&quot;,&quot;alt&quot;:&quot;散热器热阻 0.6 K/W 时：结 84.0 °C、壳 78.9 °C、散热器 76.4 °C、环境 40 °C。结温比 150 °C 的设计上限低 66.0 K。&quot;,&quot;readouts&quot;:[[&quot;结温&quot;,&quot;84.0 °C&quot;],[&quot;散热器温度&quot;,&quot;76.4 °C&quot;],[&quot;结温相对设计上限&quot;,&quot;低 66.0 K&quot;]]},{&quot;frame&quot;:&quot;t3-ladder.f02&quot;,&quot;value&quot;:&quot;0.8 K/W&quot;,&quot;alt&quot;:&quot;散热器热阻 0.8 K/W 时：结 96.1 °C、壳 91.0 °C、散热器 88.5 °C、环境 40 °C。结温比 150 °C 的设计上限低 53.9 K。&quot;,&quot;readouts&quot;:[[&quot;结温&quot;,&quot;96.1 °C&quot;],[&quot;散热器温度&quot;,&quot;88.5 °C&quot;],[&quot;结温相对设计上限&quot;,&quot;低 53.9 K&quot;]]},{&quot;frame&quot;:&quot;t3-ladder.f03&quot;,&quot;value&quot;:&quot;1.0 K/W&quot;,&quot;alt&quot;:&quot;散热器热阻 1.0 K/W 时：结 108.2 °C、壳 103.2 °C、散热器 100.6 °C、环境 40 °C。结温比 150 °C 的设计上限低 41.8 K。&quot;,&quot;readouts&quot;:[[&quot;结温&quot;,&quot;108.2 °C&quot;],[&quot;散热器温度&quot;,&quot;100.6 °C&quot;],[&quot;结温相对设计上限&quot;,&quot;低 41.8 K&quot;]]},{&quot;frame&quot;:&quot;t3-ladder&quot;,&quot;value&quot;:&quot;1.2 K/W&quot;,&quot;alt&quot;:&quot;散热器热阻 1.2 K/W 时：结 120.3 °C、壳 115.3 °C、散热器 112.8 °C、环境 40 °C。结温比 150 °C 的设计上限低 29.7 K。&quot;,&quot;readouts&quot;:[[&quot;结温&quot;,&quot;120.3 °C&quot;],[&quot;散热器温度&quot;,&quot;112.8 °C&quot;],[&quot;结温相对设计上限&quot;,&quot;低 29.7 K&quot;]]},{&quot;frame&quot;:&quot;t3-ladder.f05&quot;,&quot;value&quot;:&quot;1.4 K/W&quot;,&quot;alt&quot;:&quot;散热器热阻 1.4 K/W 时：结 132.5 °C、壳 127.4 °C、散热器 124.9 °C、环境 40 °C。结温比 150 °C 的设计上限低 17.5 K。&quot;,&quot;readouts&quot;:[[&quot;结温&quot;,&quot;132.5 °C&quot;],[&quot;散热器温度&quot;,&quot;124.9 °C&quot;],[&quot;结温相对设计上限&quot;,&quot;低 17.5 K&quot;]]},{&quot;frame&quot;:&quot;t3-ladder.f06&quot;,&quot;value&quot;:&quot;1.6 K/W&quot;,&quot;alt&quot;:&quot;散热器热阻 1.6 K/W 时：结 144.6 °C、壳 139.5 °C、散热器 137.0 °C、环境 40 °C。结温比 150 °C 的设计上限低 5.4 K。&quot;,&quot;readouts&quot;:[[&quot;结温&quot;,&quot;144.6 °C&quot;],[&quot;散热器温度&quot;,&quot;137.0 °C&quot;],[&quot;结温相对设计上限&quot;,&quot;低 5.4 K&quot;]]},{&quot;frame&quot;:&quot;t3-ladder.f07&quot;,&quot;value&quot;:&quot;1.8 K/W&quot;,&quot;alt&quot;:&quot;散热器热阻 1.8 K/W 时：结 156.7 °C、壳 151.7 °C、散热器 149.1 °C、环境 40 °C。结温比 150 °C 的设计上限高 6.7 K。&quot;,&quot;readouts&quot;:[[&quot;结温&quot;,&quot;156.7 °C&quot;],[&quot;散热器温度&quot;,&quot;149.1 °C&quot;],[&quot;结温相对设计上限&quot;,&quot;高 6.7 K&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t3-ladder.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t3-ladder.zh-CN.svg" alt="沿散热路径的四个温度：结 120.3 °C、壳 115.3 °C、散热器 112.8 °C、环境 40 °C，都低于 150 °C 的设计上限和 175 °C 的器件上限" loading="lazy"></picture></figure>

*图 1　额定功率下一只器件沿散热路径的温度。在 AIPE 网站上可以改变散热器的热阻。*

## 把热流看作电路

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t3-analogy.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t3-analogy.zh-CN.svg" alt="画成电路的散热路径：损耗是源，结到壳、壳到散热器、散热器到环境三个热阻串联，环境温度是参考点" loading="lazy"></picture></figure>

*图 2　一只器件单独用一个散热器时的散热路径，画成电路。*

稳态下，路径上某一段两端的温差与流过它的热流（功率）成正比，$$\Delta T = R_{th}\,P$$。热阻 $$R_{th}$$ 的单位是 K/W，它的作用相当于电阻，串联的热阻相加：

$$
T_j = T_a + P\,(R_{th(j-c)}
$$

$$
{} + R_{th(c-s)} + R_{th(s-a)})
$$

结到壳的热阻属于器件，写在数据手册里。壳到散热器是接触界面，散热器到环境则是散热器连同它的气流。

## 多只器件共用一个散热器

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t3-shared-sink.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t3-shared-sink.zh-CN.svg" alt="一排六只器件，各有自己的路径通到同一个 112.8 °C 的散热器，散热器再经一个 1.2 K/W 的热阻通到环境" loading="lazy"></picture></figure>

*图 3　逆变器的六只器件装在同一个散热器上。*

逆变器的六只器件装在同一个散热器上。散热器带走的是它们损耗的总和，所有器件共用同一个散热器温度：

$$
T_s = T_a + R_{th(s-a)} \sum_k P_k
$$

每个结的温度再比散热器高出“自身损耗 ×（结到壳与壳到散热器两个热阻之和）”。把散热器热阻只对一只器件的损耗来算，是这里最常见的错误：六只相同的器件，它要算六倍。

## 选择散热器

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t3-sink-selection.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t3-sink-selection.zh-CN.svg" alt="结温随散热器热阻的变化：一条直线，在 1.69 K/W 处到达 150 °C 的设计上限；选定的 1.2 K/W 对应 120.3 °C" loading="lazy"></picture></figure>

*图 4　结温随散热器到环境热阻的变化。*

设计是倒着算的。为设计选定的结温上限 $$T_{j,max}$$、环境温度和损耗是已知的。未知的是在 $$N$$ 只相同器件的情况下仍能守住上限的最大散热器热阻：

$$
R_{th(s-a)}
$$

$$
{} \le \frac{T_{j,max} - T_a - P\,(R_{th(j-c)} + R_{th(c-s)})}{N\,P}
$$

把设计上限定得低于器件的绝对上限，是为计算中没有考虑的因素留出余地：器件之间分配不均、界面老化、散热器上的热点。产品目录中的热阻只对给定的风量成立；自然对流时，只对给定的温升成立。

## 接触界面

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t3-interface.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t3-interface.zh-CN.svg" alt="两根堆叠条表示温升的分配：散热器上 72.8 K，绝缘垫上 2.5 K 或硅脂上 1.0 K，壳到结 5.1 K" loading="lazy"></picture></figure>

*图 5　温升出现在哪里：用绝缘垫时，以及只涂硅脂时。*

在壳与散热器之间，热量要穿过一个薄层：导热硅脂，或者在外壳带电时用的绝缘垫。在本设计中它影响不大，因为 91 % 的温升落在散热器上。

如果一个又大、冷却又好的散热器配一个小封装，情况就不同了。这时结到壳的热阻和界面占主导，再好的散热器也弥补不了。

## 环境温度是设计的一部分

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t3-ambient.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t3-ambient.zh-CN.svg" alt="结温随环境温度的变化：一条斜率为 1 的直线，环境 40 °C 时结温 120.3 °C，环境 69.7 °C 时到达 150 °C 的设计上限" loading="lazy"></picture></figure>

*图 6　损耗相同时结温随环境温度的变化。*

只要损耗不变，环境温度每升高 1 K，结温也升高 1 K。这里的环境指机箱内流到散热器的空气，而不是室内的空气。因此，额定值总是在给定环境温度下的额定值。

## 算例

六只代表性器件装在同一个散热器上，每只损耗 10.105 W，即[损耗估算](/academy/power-electronics/conduction-and-switching-loss-estimation-zh/)一课中 150 °C 时的损耗。各热阻和 40 °C 的环境温度均为**假设值**。

1. 散热器，承担全部六只器件的损耗：40 °C + 1.2 K/W × 6 × 10.105 W = 112.8 °C。这样高的散热器温度本身也受触碰安全和邻近元件的限制。
2. 壳：0.25 K/W 的绝缘垫只通过一只器件的损耗，壳温为 115.3 °C。结：器件内部的 0.5 K/W 同样只通过一只器件的损耗，结温为 120.3 °C。
3. 从一只器件看：0.5 + 0.25 + 6 × 1.2 = 7.95 K/W。散热器要算六次，因为六只器件都在给它加热。
4. 设计上限 150 °C 对应的最大散热器热阻：1.69 K/W。选定 1.2 K/W 时，结温距上限还有 29.7 K。
5. 换成便宜一些的 1.8 K/W 散热器：156.7 °C，超过设计上限；实际还会更高，因为损耗是按 150 °C 取的。

以上是采用假设参数的模型计算结果，不是测量值。计算只考虑稳态，不计散热器内的热扩展，也不考虑其他散热路径；各温度都是输出周期内的平均值。损耗不论结温高低都按 150 °C 取值，[电热迭代](/academy/power-electronics/electro-thermal-iteration-zh/)一课会修正这一点。

## 动手试试

```sh
python labs/power-electronics/thermal_chain.py
python labs/power-electronics/thermal_chain.py --r-sa 1.8
python labs/power-electronics/thermal_chain.py --t-ambient 60 --r-cs 0.1
```

脚本只需要 Python；如果安装了可选的 AIPE 工具，它还会把自己算出的结温与工具的结果相比较。先预测：换成 1.8 K/W 后，散热器比用 1.2 K/W 时热多少？

## 自测

1. 一只器件损耗 20 W。结到壳 0.8 K/W，壳到散热器 0.2 K/W，散热器到环境 2.0 K/W，环境温度 30 °C。结温是多少？
2. 四只这样的器件共用这个散热器。现在结温是多少？
3. 对这四只器件，要把结温保持在 125 °C，散热器热阻最大是多少？
4. 损耗不变，环境温度从 30 °C 升到 50 °C。结温怎么变？
5. 在第 2 题中，应该先改进哪一个热阻？为什么？

<details markdown="1"><summary>答案</summary>

1. 30 °C + 20 W × 3.0 K/W = 90 °C。
2. 散热器：30 °C + 2.0 K/W × 80 W = 190 °C。结：再高 20 W × 1.0 K/W，为 210 °C。远超允许值。
3. (125 − 30 − 20 × 1.0)/(4 × 20) = 0.9375，所以最大取 0.93 K/W。
4. 同样升高 20 K。
5. 散热器。80 W 流过 2.0 K/W，占 180 K 温升中的 160 K；器件和界面合起来只占 20 K。

</details>

## AIPE 中的应用

[AIPE Thermal Design](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/v0.3.2/docs/models.md) 可以计算任意数量的开关位置装在共用散热器上时的这种网络。安装该工具后，实验把同样的六只器件和热阻交给它，并同时打印两个结温；两者在舍入误差范围内一致。

该工具还能由几何尺寸和风量估算平板翅片散热器的热阻，而本课把这个热阻当作已知数。那些结果是带有适用范围说明的经验关联式估算，不是流场仿真，也不是测量值。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- N. Mohan, T. M. Undeland, W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 第 3 版, Wiley, 2003：元件温度控制与散热器一章。
- J. G. Kassakian, D. J. Perreault, G. C. Verghese, M. F. Schlecht, *Principles of Power Electronics*, 第 2 版, Cambridge University Press, 2023：热建模与散热一章。
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[损耗预算与效率曲线](/academy/power-electronics/loss-breakdown-and-efficiency-curves-zh/)。下一课：[瞬态热设计](/academy/power-electronics/transient-thermal-design-zh/)。

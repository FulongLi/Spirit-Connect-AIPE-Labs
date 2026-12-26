---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/losses-and-thermal/transient-thermal-design.zh-CN.md
concept: transient-thermal-design
covers: []
domain: power-electronics
en_url: /academy/power-electronics/transient-thermal-design/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/thermal_transient.py
labs:
- labs/power-electronics/thermal_transient.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.thermal
next_links:
- title: 电热迭代
  url: /academy/power-electronics/electro-thermal-iteration-zh/
permalink: /academy/power-electronics/transient-thermal-design-zh/
prerequisite_links:
- title: 热网络与散热器选型
  url: /academy/power-electronics/thermal-networks-and-heatsink-selection-zh/
render_with_liquid: false
source_path: curriculum/power-electronics/losses-and-thermal/transient-thermal-design.zh-CN.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: e18411b76530b13115fd5ad40e830b8a9d02ba926fb57e49654951d0f72c6ad5
title: 瞬态热设计
track: losses-and-thermal
translation_status: machine-translation
translations:
  en: /academy/power-electronics/transient-thermal-design/
  zh: /academy/power-electronics/transient-thermal-design-zh/
zh_url: /academy/power-electronics/transient-thermal-design-zh/
---

<p class="academy-lesson-position">第 2 课（共 3 课）· 热管理</p>

热阻链给出的是平均结温。结本身很小，几毫秒内就能跟上损耗的变化，所以它围绕平均值波动，过载时还会明显高出平均值。

## 学完能做什么

- 读懂瞬态热阻抗（下文简称热阻抗）曲线和 Foster 网络。
- 估算周期性损耗下结温的波动。
- 对照结温上限校核过载和零速工况。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-ripple.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-ripple.zh-CN.svg" alt="一个 50 Hz 周期内：一个位置的损耗周期性脉动，最高 34 W，结温在 119.0 °C 与 122.6 °C 之间波动，平均值为 120.3 °C" loading="lazy"></picture></figure>

*图 1　一个输出周期内一个位置的损耗及其结温。*

## 热阻抗

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-impedance.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-impedance.zh-CN.svg" alt="双对数坐标上热阻抗随时间的变化：结到壳在十毫秒时为 0.20 K/W，最终为 0.5 K/W；结到环境要持续上升几分钟，到 7.95 K/W" loading="lazy"></picture></figure>

*图 2　功率阶跃之后每瓦温升随时间的变化。*

散热路径的每一部分既导热，也储热。因此，在功率阶跃 $$P$$ 之后，结温是逐渐上升的，

$$
\Delta T_j(t) = P\,Z_{th}(t)
$$

热阻抗 $$Z_{th}(t)$$ 最终趋于热阻。对十毫秒的脉冲，结只“看到”结到壳热阻的不到一半，完全看不到散热器。

## 能复现这条曲线的网络

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-foster.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-foster.zh-CN.svg" alt="由四个环节组成的链，每个环节是一个热阻并联一个热容，时间常数从 0.4 ms 到 300 ms" loading="lazy"></picture></figure>

*图 3　结到壳用四组热阻和时间常数表示。*

数据手册把 $$Z_{th}$$ 画成曲线，或者给出几组热阻 $$R_k$$ 和时间常数 $$\tau_k$$：

$$
Z_{th}(t) = \sum_k R_k\left(1 - e^{-t/\tau_k}\right)
$$

这种 Foster 形式是拟合的结果。各组参数能复现结温，但并不对应器件的各层，网络内部的节点也没有物理意义上的温度。

壳连同绝缘垫，以及散热器，在这里作为更慢的环节接在后面。这是一种近似：它让这些部分从一开始就升温，所以几秒到几分钟内的温升算得偏快。

## 输出频率下的波动

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-ripple-frequency.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-ripple-frequency.zh-CN.svg" alt="结温峰峰值随输出频率的变化：0.5 Hz 时 15.4 K，5 Hz 时 8.9 K，50 Hz 时 3.6 K，200 Hz 时 1.8 K" loading="lazy"></picture></figure>

*图 4　损耗相同时结温波动与输出频率的关系。*

在逆变器中，每个位置的损耗每个输出周期脉动一次，如图 1 所示。网络中快的环节跟得上这个脉动，慢的环节只感受到平均值。输出频率越低，跟得上的环节越多，波动就越大。

波动要算两笔账。温度上限针对的是它的峰值，而不是平均值。它的幅值重复千百万次，会使键合线和焊层疲劳老化，幅值越大越严重。

## 零速

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-standstill.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-standstill.zh-CN.svg" alt="电流停在最不利角度时六只器件的损耗：一只损耗 23.2 W，其余在 3.7 W 到 14.6 W 之间，而正常旋转时每只为 10.1 W" loading="lazy"></picture></figure>

*图 5　零速时六只器件的损耗，电流停在使其中一只负担最重的角度。*

电机驱动装置在零速下保持转矩时，电流不再变化，输出电压几乎为零。此时有一只器件一直承受峰值电流，周期内的平均作用消失了。散热器感受到的总损耗几乎不变，所以多出来的温升落在这一只器件自身的热阻上。

电机驱动装置在低输出频率下要降额，原因就在这里；在本设计中，设计裕量足以应对。

## 过载

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;t4-overload&quot;,&quot;id&quot;:&quot;overload-duration&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;过载持续时间&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;t4-overload.f01&quot;,&quot;value&quot;:&quot;1 s&quot;,&quot;alt&quot;:&quot;过载 1 s 后，结温的平均值为 123.4 °C，波动峰值为 126.8 °C，比 150 °C 的设计上限低 23.2 K。峰值在 159 s 后到达上限。&quot;,&quot;readouts&quot;:[[&quot;结温平均值&quot;,&quot;123.4 °C&quot;],[&quot;波动峰值&quot;,&quot;126.8 °C&quot;],[&quot;峰值相对设计上限&quot;,&quot;低 23.2 K&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f02&quot;,&quot;value&quot;:&quot;3 s&quot;,&quot;alt&quot;:&quot;过载 3 s 后，结温的平均值为 124.4 °C，波动峰值为 127.8 °C，比 150 °C 的设计上限低 22.2 K。峰值在 159 s 后到达上限。&quot;,&quot;readouts&quot;:[[&quot;结温平均值&quot;,&quot;124.4 °C&quot;],[&quot;波动峰值&quot;,&quot;127.8 °C&quot;],[&quot;峰值相对设计上限&quot;,&quot;低 22.2 K&quot;]]},{&quot;frame&quot;:&quot;t4-overload&quot;,&quot;value&quot;:&quot;10 s&quot;,&quot;alt&quot;:&quot;过载 10 s 后，结温的平均值为 126.2 °C，波动峰值为 129.6 °C，比 150 °C 的设计上限低 20.4 K。峰值在 159 s 后到达上限。&quot;,&quot;readouts&quot;:[[&quot;结温平均值&quot;,&quot;126.2 °C&quot;],[&quot;波动峰值&quot;,&quot;129.6 °C&quot;],[&quot;峰值相对设计上限&quot;,&quot;低 20.4 K&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f04&quot;,&quot;value&quot;:&quot;30 s&quot;,&quot;alt&quot;:&quot;过载 30 s 后，结温的平均值为 130.2 °C，波动峰值为 133.7 °C，比 150 °C 的设计上限低 16.3 K。峰值在 159 s 后到达上限。&quot;,&quot;readouts&quot;:[[&quot;结温平均值&quot;,&quot;130.2 °C&quot;],[&quot;波动峰值&quot;,&quot;133.7 °C&quot;],[&quot;峰值相对设计上限&quot;,&quot;低 16.3 K&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f05&quot;,&quot;value&quot;:&quot;60 s&quot;,&quot;alt&quot;:&quot;过载 60 s 后，结温的平均值为 135.4 °C，波动峰值为 138.8 °C，比 150 °C 的设计上限低 11.2 K。峰值在 159 s 后到达上限。&quot;,&quot;readouts&quot;:[[&quot;结温平均值&quot;,&quot;135.4 °C&quot;],[&quot;波动峰值&quot;,&quot;138.8 °C&quot;],[&quot;峰值相对设计上限&quot;,&quot;低 11.2 K&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f06&quot;,&quot;value&quot;:&quot;100 s&quot;,&quot;alt&quot;:&quot;过载 100 s 后，结温的平均值为 140.8 °C，波动峰值为 144.2 °C，比 150 °C 的设计上限低 5.8 K。峰值在 159 s 后到达上限。&quot;,&quot;readouts&quot;:[[&quot;结温平均值&quot;,&quot;140.8 °C&quot;],[&quot;波动峰值&quot;,&quot;144.2 °C&quot;],[&quot;峰值相对设计上限&quot;,&quot;低 5.8 K&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f07&quot;,&quot;value&quot;:&quot;300 s&quot;,&quot;alt&quot;:&quot;过载 300 s 后，结温的平均值为 153.9 °C，波动峰值为 157.4 °C，比 150 °C 的设计上限高 7.4 K。峰值在 159 s 后到达上限。&quot;,&quot;readouts&quot;:[[&quot;结温平均值&quot;,&quot;153.9 °C&quot;],[&quot;波动峰值&quot;,&quot;157.4 °C&quot;],[&quot;峰值相对设计上限&quot;,&quot;高 7.4 K&quot;]]},{&quot;frame&quot;:&quot;t4-overload.f08&quot;,&quot;value&quot;:&quot;1000 s&quot;,&quot;alt&quot;:&quot;过载 1000 s 后，结温的平均值为 158.6 °C，波动峰值为 162.0 °C，比 150 °C 的设计上限高 12.0 K。峰值在 159 s 后到达上限。&quot;,&quot;readouts&quot;:[[&quot;结温平均值&quot;,&quot;158.6 °C&quot;],[&quot;波动峰值&quot;,&quot;162.0 °C&quot;],[&quot;峰值相对设计上限&quot;,&quot;高 12.0 K&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/losses-and-thermal/t4-overload.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/losses-and-thermal/t4-overload.zh-CN.svg" alt="125% 过载期间结温的平均值和峰值随时间的变化（对数时间轴）：10 s 后峰值为 129.6 °C，159 s 后峰值到达 150 °C 的设计上限" loading="lazy"></picture></figure>

*图 6　负载从额定值阶跃到 125 % 之后的结温。在 AIPE 网站上可以改变过载的持续时间。*

短时过载相当于在稳态之上叠加一个损耗阶跃。多出的损耗 $$\Delta P$$ 使结温升高

$$
\Delta T_j(t) = \Delta P\,Z_{th(j-a)}(t)
$$

其中到环境的热阻抗包含散热器，并且散热器由它上面的全部器件共同加热。散热器的时间常数以分钟计，为过载赢得了时间：长期持续会过热的过载，可以允许持续若干秒。

## 算例

逆变器的一个开关位置，散热路径与上一课相同，损耗按热态取值。各热时间常数均为**假设值**。

1. 一个输出周期内的损耗：平均 10.105 W，峰值 34.0 W。
2. 结到壳的热阻抗：1 ms 后为 0.069 K/W，最终为 0.5 K/W。
3. 50 Hz 时，结温围绕平均值 120.3 °C 波动，峰峰值 3.65 K。
4. 5 Hz 时，损耗波形不变，波动为 8.9 K。
5. 零速，桥臂的两只器件各导通一半时间：负担最重的那只器件损耗 23.2 W，结温达到 130.8 °C。
6. 125 % 过载持续 10 s：平均结温升高 5.8 K，波动的峰值达到 129.6 °C。实验脚本给出何时会越过设计上限。

以上是采用假设参数的模型计算结果，不是测量值。这里的损耗没有随温度修正，所以过载若一直持续，最终温度会比本模型给出的更高。

## 动手试试

```sh
python labs/power-electronics/thermal_transient.py
python labs/power-electronics/thermal_transient.py --f-out 5
python labs/power-electronics/thermal_transient.py --overload-time 60
```

脚本只需要 Python；如果安装了可选的 AIPE 工具，它还会把自己算出的波动与工具的结果相比较。先预测：过载 60 s 而不是 10 s，温升是六倍吗？

## 自测

1. 一只器件在 10 ms 时的热阻抗为 0.15 K/W。一个 200 W 的单脉冲持续 10 ms，起始结温 80 °C。脉冲结束时结温是多少？
2. 一个 Foster 网络只有一组参数：0.4 K/W、50 ms。50 ms 后它的热阻抗是多少？
3. 损耗不变，输出频率从 50 Hz 降到 2 Hz。结温的平均值和峰值怎么变？
4. 零速时有一只器件的结温高得多，散热器却几乎没有升温。为什么？
5. 一个散热器的热阻为 1.0 K/W，时间常数 200 s。损耗阶跃增加 50 W，20 s 后它升温多少？

<details markdown="1"><summary>答案</summary>

1. 80 °C + 200 W × 0.15 K/W = 110 °C。
2. 0.4 K/W × (1 − 1/e) = 0.25 K/W。
3. 平均值不变，因为平均损耗相同。峰值升高，因为网络中更慢的环节现在也跟得上脉动了。
4. 六只器件的损耗之和与输出旋转时差不多。变的只是损耗在器件之间的分配，而散热器感受到的是总和。
5. 50 W × 1.0 K/W × (1 − e^(−0.1)) = 4.8 K。

</details>

## AIPE 中的应用

[AIPE Thermal Design](https://github.com/AIPE-Labs/AIPE-Thermal-Design/blob/v0.3.2/docs/models.md) 可以由损耗曲线和 Foster 或 Cauer 热阻抗计算一个重复周期内的结温波动。安装该工具后，实验把同样的损耗曲线和网络交给它，并同时打印两个结果；结相对于壳的波动在舍入误差范围内一致。

零速工况和过载阶跃只由本实验计算，没有与工具比较过。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- N. Mohan, T. M. Undeland, W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 第 3 版, Wiley, 2003：元件温度控制一章中的瞬态热阻抗。
- J. G. Kassakian, D. J. Perreault, G. C. Verghese, M. F. Schlecht, *Principles of Power Electronics*, 第 2 版, Cambridge University Press, 2023：热建模与散热一章。
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[热网络与散热器选型](/academy/power-electronics/thermal-networks-and-heatsink-selection-zh/)。下一课：[电热迭代](/academy/power-electronics/electro-thermal-iteration-zh/)。

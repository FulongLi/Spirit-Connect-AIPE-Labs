---
academic_references:
- mit-22-081j-2010
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/variability-ramps-and-smoothing.zh-CN.md
concept: variability-ramps-and-smoothing
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/variability-ramps-and-smoothing/
estimated_time: 45
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_ramps_smoothing.py
labs:
- labs/renewable-energy/re_ramps_smoothing.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.integration
next_links:
- title: 混合电站：光伏、风电与电池共用一条直流母线
  url: /academy/renewable-energy/pv-storage-hybrid-system-zh/
permalink: /academy/renewable-energy/variability-ramps-and-smoothing-zh/
prerequisite_links:
- title: 从阵列到电网：系统结构与直流母线
  url: /academy/renewable-energy/pv-inverter-architectures-zh/
- title: 储能：能量、功率与循环次数
  url: /academy/renewable-energy/storage-technologies-and-sizing-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/variability-ramps-and-smoothing.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 899aa3bff312ddf8dfe2299249e1fd2219064008c55bff3cdcad33ab869181d3
title: 波动性：功率爬坡、平滑与限电
track: grid-integration-and-systems
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/variability-ramps-and-smoothing/
  zh: /academy/renewable-energy/variability-ramps-and-smoothing-zh/
zh_url: /academy/renewable-energy/variability-ramps-and-smoothing-zh/
---

> 模块：`re.integration` · 并网集成与稳定性，第 2 课 · 难度：本科 · 建议用时：45 分钟 · 实验：`labs/renewable-energy/re_ramps_smoothing.py`

电站下午比正午发得少，电网可以接受。让电网为难的是发电功率在半分钟之内掉下来。一座小电站无关紧要，分布在一片区域里的许多电站还会相互平均；本课只取一座电站来看清机理。本课测量云经过时电站输出变化得多快，以及要让它慢下来需要什么。

## 学完能做什么

- 用功率曲线在一个时间步长内的爬坡来衡量波动性，并计算云经过时造成的爬坡。
- 计算把电站限制在爬坡率限值之内所需的电池功率和能量。
- 从各自的损失比较储能平滑与限电，并说出备用能让电站为频率控制提供什么。

## 核心图

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re12-cloud&quot;,&quot;id&quot;:&quot;ramp-limit&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;允许的爬坡率&quot;,&quot;default&quot;:1,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re12-cloud.f01&quot;,&quot;value&quot;:&quot;每分钟 5 %&quot;,&quot;alt&quot;:&quot;爬坡率限值为每分钟逆变器额定功率的 5 % 时，云到来的过程中电池最多提供 4.45 kW、共 352 Wh，570 s 后输出与阵列功率相遇。&quot;,&quot;readouts&quot;:[[&quot;电池最大功率&quot;,&quot;4.45 kW&quot;],[&quot;电池能量&quot;,&quot;352 Wh&quot;],[&quot;输出与阵列功率相遇所需时间&quot;,&quot;570 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud&quot;,&quot;value&quot;:&quot;每分钟 10 %&quot;,&quot;alt&quot;:&quot;爬坡率限值为每分钟逆变器额定功率的 10 % 时，云到来的过程中电池最多提供 4.20 kW、共 165 Wh，283 s 后输出与阵列功率相遇。&quot;,&quot;readouts&quot;:[[&quot;电池最大功率&quot;,&quot;4.20 kW&quot;],[&quot;电池能量&quot;,&quot;165 Wh&quot;],[&quot;输出与阵列功率相遇所需时间&quot;,&quot;283 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f03&quot;,&quot;value&quot;:&quot;每分钟 20 %&quot;,&quot;alt&quot;:&quot;爬坡率限值为每分钟逆变器额定功率的 20 % 时，云到来的过程中电池最多提供 3.70 kW、共 72 Wh，141 s 后输出与阵列功率相遇。&quot;,&quot;readouts&quot;:[[&quot;电池最大功率&quot;,&quot;3.70 kW&quot;],[&quot;电池能量&quot;,&quot;72 Wh&quot;],[&quot;输出与阵列功率相遇所需时间&quot;,&quot;141 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f04&quot;,&quot;value&quot;:&quot;每分钟 30 %&quot;,&quot;alt&quot;:&quot;爬坡率限值为每分钟逆变器额定功率的 30 % 时，云到来的过程中电池最多提供 3.20 kW、共 41 Wh，94 s 后输出与阵列功率相遇。&quot;,&quot;readouts&quot;:[[&quot;电池最大功率&quot;,&quot;3.20 kW&quot;],[&quot;电池能量&quot;,&quot;41 Wh&quot;],[&quot;输出与阵列功率相遇所需时间&quot;,&quot;94 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f05&quot;,&quot;value&quot;:&quot;每分钟 40 %&quot;,&quot;alt&quot;:&quot;爬坡率限值为每分钟逆变器额定功率的 40 % 时，云到来的过程中电池最多提供 2.70 kW、共 26 Wh，70 s 后输出与阵列功率相遇。&quot;,&quot;readouts&quot;:[[&quot;电池最大功率&quot;,&quot;2.70 kW&quot;],[&quot;电池能量&quot;,&quot;26 Wh&quot;],[&quot;输出与阵列功率相遇所需时间&quot;,&quot;70 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f06&quot;,&quot;value&quot;:&quot;每分钟 60 %&quot;,&quot;alt&quot;:&quot;爬坡率限值为每分钟逆变器额定功率的 60 % 时，云到来的过程中电池最多提供 1.70 kW、共 10 Wh，47 s 后输出与阵列功率相遇。&quot;,&quot;readouts&quot;:[[&quot;电池最大功率&quot;,&quot;1.70 kW&quot;],[&quot;电池能量&quot;,&quot;10 Wh&quot;],[&quot;输出与阵列功率相遇所需时间&quot;,&quot;47 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f07&quot;,&quot;value&quot;:&quot;每分钟 80 %&quot;,&quot;alt&quot;:&quot;爬坡率限值为每分钟逆变器额定功率的 80 % 时，云到来的过程中电池最多提供 0.70 kW、共 3 Wh，35 s 后输出与阵列功率相遇。&quot;,&quot;readouts&quot;:[[&quot;电池最大功率&quot;,&quot;0.70 kW&quot;],[&quot;电池能量&quot;,&quot;3 Wh&quot;],[&quot;输出与阵列功率相遇所需时间&quot;,&quot;35 s&quot;]]},{&quot;frame&quot;:&quot;re12-cloud.f08&quot;,&quot;value&quot;:&quot;每分钟 100 %&quot;,&quot;alt&quot;:&quot;爬坡率限值为每分钟逆变器额定功率的 100 % 时，云到来的过程中电池最多提供 0.02 kW、共 0 Wh，30 s 后输出与阵列功率相遇。&quot;,&quot;readouts&quot;:[[&quot;电池最大功率&quot;,&quot;0.02 kW&quot;],[&quot;电池能量&quot;,&quot;0 Wh&quot;],[&quot;输出与阵列功率相遇所需时间&quot;,&quot;30 s&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-cloud.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-cloud.zh-CN.svg" alt="一幅十分钟内功率随时间变化的图：阵列的功率在三十秒内陡降，电站的输出沿直线下降并在稍后与它相遇，两者之间的面积涂了阴影" loading="lazy"></picture></figure>

*图 1　云到来时阵列的功率和电站的输出。在 AIPE 网站上可以改变允许的爬坡率。*

合成日里的云在半分钟内掠过阵列。阵列的功率立即跟着光照变化，电站本来也会这样。如果输出只能以有限的速率变化，就必须有什么来补上差额：图中的阴影面积，也就是来自电池的能量。

云、云的边缘和爬坡率限值都是课程电站的。它们是假设的，这一天是合成的，背后没有任何实测的辐照度。

## 测量爬坡

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-window.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-window.zh-CN.svg" alt="五根水平条：用三十秒、一分钟、五分钟和十五分钟的窗口测得的阵列最大爬坡率，一根比一根短得多，以及电站的爬坡率限值" loading="lazy"></picture></figure>

*图 2　云经过时用不同长度的窗口测得的阵列最大爬坡率。*

爬坡是功率在时间 $$\Delta t$$ 内的变化 $$\Delta P$$，通常表示为每分钟占额定功率 $$P_{rated}$$ 的份额：

$$
r = \frac{\Delta P}{\Delta t\;P_{rated}}
$$

这个数取决于窗口。同一片云，用 30 s 的窗口量是每分钟 94.0 %，用一分钟的窗口量是 47.1 %，用一刻钟的窗口量是 3.2 %。每十五分钟采样一次的序列，比如本课程的合成日，显示不出云造成的影响。

## 平滑所需的功率和能量

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-need.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-need.zh-CN.svg" alt="两幅随允许爬坡率变化的图：电池功率沿直线下降；电池能量起初下降很快，然后变慢" loading="lazy"></picture></figure>

*图 3　云到来时所需的电池功率和能量随允许爬坡率的变化。*

设阵列的功率下降 $$\Delta P$$，比输出按速率 $$R$$（瓦每秒）所能跟随的快得多。电池起初必须提供几乎整个台阶，此后差额沿直线缩小，形成一个三角形，它的面积就是能量：

$$
P_{b} \approx \Delta P, \qquad E_{b} \approx \frac{\Delta P^2}{2\,R} - \frac{\Delta P\,T}{2}
$$

第二项扣掉了云的边缘经过的时间 $$T$$ 内阵列自己还在发出的部分。电池中的损耗没有计入。

所以限值几乎不改变电池所需的功率，但允许的爬坡率减半时能量大约加倍。与一组为全天搬移能量而配置的电池相比，两者都很小：平滑需要的是功率，而且时间很短。

## 储存还是限电

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-going.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-going.zh-CN.svg" alt="云离开时功率随时间变化的图：阵列的功率陡升，输出沿直线上升并在稍后与它相遇；两者之间的面积涂了阴影" loading="lazy"></picture></figure>

*图 4　云离开时阵列的功率和电站的输出。*

云离开时，阵列提供的功率超过输出此刻允许接受的功率。电池可以把多余的部分存起来。或者让跟踪器把阵列压住，离开最大功率点：这就是限电，阴影部分的能量就不收取了。

云到来时，限电无能为力。已经不存在的功率是压不住的。只有储能，或者事先压着不发的功率，才能填上这个缺口。

## 备用

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re12-headroom.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re12-headroom.zh-CN.svg" alt="一幅 24 小时的图，两条形状相同的曲线，一条比另一条低一个固定的量；两者之间的带状区域涂了阴影" loading="lazy"></picture></figure>

*图 5　合成日中把阵列压低一千瓦运行。*

事先压着不发的功率就是备用。运行在可发功率之下的电站，在云到来时或电网频率下降时，可以立即提高输出。

它为此全天付出代价。从阵列发得出的功率中最多压住一千瓦不发，这一天的 53.1 kWh 中要损失 10.7 kWh。

## 算例

课程电站和它合成日里的云。所有数值均为假设。

1. 云透过 35 % 的辐照度，在 30 s 内掠过阵列。阵列在直流母线处的功率从 7.39 kW 降到 2.69 kW，下降 4.70 kW。
2. 这相当于每分钟逆变器额定功率 10 kW 的 94.0 %，而电站应当保持在 10 % 以内。
3. 为此电池最多提供 4.20 kW、共 165 Wh，283 s 后输出与阵列的功率相遇。这是电池功率的 41 %。
4. 云离开时，阵列的功率上升 3.66 kW。电池最多吸收 3.16 kW、共 94 Wh；没有电池的话，这部分能量就不收取。

以上是对一座假设的电站和一片合成的云的计算，不是测量值。

## 动手试试

```sh
python labs/renewable-energy/re_ramps_smoothing.py
python labs/renewable-energy/re_ramps_smoothing.py --ramp-limit 0.05
python labs/renewable-energy/re_ramps_smoothing.py --ramp-limit 0.4
```

脚本只需要 Python。云、云的边缘、爬坡率限值和电池都取自 `plant_design.py`。

先预测：爬坡率限值减半。电池功率怎样变化？电池能量呢？

## 自测

1. 额定 12 kW 的电站，功率在 20 s 内下降 3 kW。以每分钟占额定功率的份额表示，爬坡率是多少？
2. 这座电站的输出每分钟只能变化额定功率的 10 %。输出要多久才能跟上 3 kW 的下降？
3. 把下降看成突然发生，估算这段时间里电池提供的能量。
4. 为什么限电能平滑上升沿，却不能平滑下降沿？
5. 同一座电站的一个序列每 15 分钟一个值，相邻两个值之间的最大变化是 3 kW。它显示的爬坡率是多少？为什么这会误导？

<details markdown="1"><summary>答案</summary>

1. 三分之一分钟内 3 kW，即每分钟 9 kW，是 12 kW 的 75 %。
2. 12 kW 的 10 % 是每分钟 1.2 kW，所以 3 kW/每分钟 1.2 kW = 2.5 min。
3. 一个三角形：3 kW × 2.5 min/2 = 3.75 kW·min，即 62.5 Wh。
4. 上升沿上阵列提供的功率超过输出允许接受的功率，多余的部分可以不收取。下降沿上阵列提供的功率变少，没有什么可以舍弃来弥补它。
5. 3 kW/15 min = 每分钟 0.2 kW，是额定功率的 1.7 %。这个序列分不清变化是用了 15 分钟还是 20 秒。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具计算爬坡；这些数以本实验为准。它在云的边缘经过时每秒计算一次 `plant_design.py` 的合成日，而合成日每十五分钟一次的采样正好错过了这些边缘。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[电压抬升与承载力：一条馈线能接纳多少](/academy/renewable-energy/hosting-capacity-and-voltage-rise-zh/)。下一课：[混合电站：光伏、风电与电池共用一条直流母线](/academy/renewable-energy/pv-storage-hybrid-system-zh/)。

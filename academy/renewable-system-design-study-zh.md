---
academic_references:
- mit-22-081j-2010
- mit-15-031j-2012
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/renewable-system-design-study.zh-CN.md
concept: renewable-system-design-study
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/renewable-system-design-study/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_design_study.py
labs:
- labs/renewable-energy/re_design_study.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.system-design
next_links: []
permalink: /academy/renewable-energy/renewable-system-design-study-zh/
prerequisite_links:
- title: 能量管理：规则调度与优化调度
  url: /academy/renewable-energy/rule-based-and-optimal-dispatch-zh/
- title: 电压抬升与承载力：一条馈线能接纳多少
  url: /academy/renewable-energy/hosting-capacity-and-voltage-rise-zh/
- title: 从规格到设计评审
  url: /academy/power-electronics/converter-specification-to-design-review-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/renewable-system-design-study.zh-CN.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: b28236df66379c7662ee42a8f6ae9151b635a08dc18281010b7062baced4e02b
title: 设计研究：为一个场址确定光伏、电池与逆变器容量
track: grid-integration-and-systems
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/renewable-system-design-study/
  zh: /academy/renewable-energy/renewable-system-design-study-zh/
zh_url: /academy/renewable-energy/renewable-system-design-study-zh/
---

> 模块：`re.system-design` · 可再生能源系统设计，第 1 课 · 难度：本科 · 建议用时：55 分钟 · 实验：`labs/renewable-energy/re_design_study.py`

本课程的电站是给定的：两个组串、一组电池、一台逆变器。设计者拿到的却是一个场址，必须自己决定用几个组串、多大的电池和哪一台逆变器。本课为课程的场址做出这些决定，并把它们写下来，让别人可以核对。

## 学完能做什么

- 把负载曲线和资源转化为需求：能量、峰值功率和要覆盖的份额。
- 通过扫描参数确定阵列、电池和逆变器的大小，按自给率和全天费用读出再加大也收益不多的地方。
- 对照课程中遇到的各个限值校核设计，并把它写成一张需求、数值、裕量和依据的表。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-table.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-table.zh-CN.svg" alt="四根横条，对应设计的四个限值：组串低温开路电压、逆变器最大功率、电池最大电流和并网点电压抬升，各自标有数值、限值和裕量" loading="lazy"></picture></figure>

*图 1　课程电站的设计与课程中遇到的四个限值。*

每项需求都有了数值、限值和裕量，而且每个数值都指向得出它的那次计算，设计才算完成。这就是[从规格到设计评审](/academy/power-electronics/converter-specification-to-design-review-zh/)里的那张表，只是对象从变换器换成了电站。

设数值为 $$x$$，限值为 $$x_{max}$$，裕量就是

$$
m = 1 - \frac{x}{x_{max}}
$$

最小的裕量指出设计紧在哪里。这里是低温下组串电压与直流母线电压之间的裕量。所有参数都是假设的。

## 从场址到需求

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-day.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-day.zh-CN.svg" alt="一天中负载和三条发电曲线的图，分别对应一个、两个、三个组串加风力机：负载在傍晚最大，发电在中午最大" loading="lazy"></picture></figure>

*图 2　场址的负载，以及三种阵列规模下阵列和风力机能提供的功率。*

一个场址就是一条负载曲线加上资源。这一天的负载是 101.2 kWh，峰值 9.4 kW。负载的峰值决定并网容量，能量决定阵列和电池的大小，发电的峰值决定逆变器的大小。

资源是每个组串 26.5 kWh，外加风电 24.1 kWh。两个组串时，电站的发电量是负载用电量的四分之三，但并不在负载需要的时候。负载中由电站自己覆盖的份额，即[混合电站：光伏、风电与电池共用一条直流母线](/academy/renewable-energy/pv-storage-hybrid-system-zh/)中的自给率，就是评判设计的指标。

## 扫描电池容量

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re15-sweep&quot;,&quot;id&quot;:&quot;battery-capacity&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;电池容量&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re15-sweep.f01&quot;,&quot;value&quot;:&quot;0 kWh&quot;,&quot;alt&quot;:&quot;电池为 0 kWh 时，这一天的自给率：1 个组串 42.3 %，2 个组串 47.2 %，3 个组串 50.1 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;42.3 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;47.2 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;50.1 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f02&quot;,&quot;value&quot;:&quot;4 kWh&quot;,&quot;alt&quot;:&quot;电池为 4 kWh 时，这一天的自给率：1 个组串 45.4 %，2 个组串 50.3 %，3 个组串 53.2 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;45.4 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;50.3 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;53.2 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f03&quot;,&quot;value&quot;:&quot;8 kWh&quot;,&quot;alt&quot;:&quot;电池为 8 kWh 时，这一天的自给率：1 个组串 48.5 %，2 个组串 53.4 %，3 个组串 56.3 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;48.5 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;53.4 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;56.3 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f04&quot;,&quot;value&quot;:&quot;12 kWh&quot;,&quot;alt&quot;:&quot;电池为 12 kWh 时，这一天的自给率：1 个组串 49.0 %，2 个组串 56.5 %，3 个组串 59.4 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;49.0 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;56.5 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;59.4 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f05&quot;,&quot;value&quot;:&quot;16 kWh&quot;,&quot;alt&quot;:&quot;电池为 16 kWh 时，这一天的自给率：1 个组串 49.0 %，2 个组串 59.6 %，3 个组串 62.5 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;49.0 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;59.6 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;62.5 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep&quot;,&quot;value&quot;:&quot;20 kWh&quot;,&quot;alt&quot;:&quot;电池为 20 kWh 时，这一天的自给率：1 个组串 49.0 %，2 个组串 62.7 %，3 个组串 65.6 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;49.0 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;62.7 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;65.6 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f07&quot;,&quot;value&quot;:&quot;24 kWh&quot;,&quot;alt&quot;:&quot;电池为 24 kWh 时，这一天的自给率：1 个组串 49.1 %，2 个组串 65.9 %，3 个组串 68.8 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;49.1 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;65.9 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;68.8 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f08&quot;,&quot;value&quot;:&quot;28 kWh&quot;,&quot;alt&quot;:&quot;电池为 28 kWh 时，这一天的自给率：1 个组串 49.1 %，2 个组串 69.0 %，3 个组串 71.9 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;49.1 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;69.0 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;71.9 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f09&quot;,&quot;value&quot;:&quot;32 kWh&quot;,&quot;alt&quot;:&quot;电池为 32 kWh 时，这一天的自给率：1 个组串 49.1 %，2 个组串 72.1 %，3 个组串 75.0 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;49.1 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;72.1 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;75.0 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f10&quot;,&quot;value&quot;:&quot;36 kWh&quot;,&quot;alt&quot;:&quot;电池为 36 kWh 时，这一天的自给率：1 个组串 49.1 %，2 个组串 73.6 %，3 个组串 78.2 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;49.1 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;73.6 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;78.2 %&quot;]]},{&quot;frame&quot;:&quot;re15-sweep.f11&quot;,&quot;value&quot;:&quot;40 kWh&quot;,&quot;alt&quot;:&quot;电池为 40 kWh 时，这一天的自给率：1 个组串 49.1 %，2 个组串 73.7 %，3 个组串 81.3 %。&quot;,&quot;readouts&quot;:[[&quot;自给率，1 个组串&quot;,&quot;49.1 %&quot;],[&quot;自给率，2 个组串&quot;,&quot;73.7 %&quot;],[&quot;自给率，3 个组串&quot;,&quot;81.3 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-sweep.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-sweep.zh-CN.svg" alt="这一天的自给率随电池容量变化的图，一个、两个、三个组串各一条曲线：第一条很早变平，第二条较晚变平，第三条一直不变平" loading="lazy"></picture></figure>

*图 3　自给率与电池容量的关系。在 AIPE 网站上可以改变容量。*

扫描就是只改变一个量，把整个计算重做一遍。这里电池容量从零变到 40 kWh，每个设计都把这一天反复运行，直到结束时回到开始的状态。

每条曲线先直线上升，然后弯折。弯折处就是富余用完的地方：一个组串时在 9 kWh 附近，两个组串时在 34 kWh 附近。过了弯折，电池再大也存不进更多的电，因为已经没有可存的了。

课程的设计是两个组串配 20.5 kWh，位于直线段上。它达到 63.1 %。

## 一天的费用

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-cost.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-cost.zh-CN.svg" alt="全天费用随电池容量变化的图，一个、两个、三个组串各一条曲线：三条下降的曲线，其中两个组串的那条在接近右端处又回升" loading="lazy"></picture></figure>

*图 4　给定电价下的全天费用与电池容量的关系。*

在[能量管理：规则调度与优化调度](/academy/renewable-energy/rule-based-and-optimal-dispatch-zh/)的电价下，只要电池还能找到富余，电费就下降。过了弯折处它又回升：两个组串时，34 kWh 那一天的费用最低。

更大的电池会被规则在夜里便宜的时段放得更深，而同样多的富余还得把它重新充满。电价是虚构的，不对应任何货币。

这项研究说不出什么值得买。那需要组件、单体和逆变器的价格，而这里一个都没有假设。它能说的是，再加大到哪里就收益不多了。

## 加阵列还是加电池

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re15-options.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re15-options.zh-CN.svg" alt="自给率的四根横条：原设计、加第三个组串、电池加倍、两者都加" loading="lazy"></picture></figure>

*图 5　原设计和三种更大的设计。*

只加第三个组串，自给率升到 66.0 %。

这时逆变器在中午停在额定功率上，有 3.4 kWh 收不下来：10 kW 对两个组串绰绰有余，对三个组串就紧了。

只把电池加倍，自给率升到 73.7 %。两者都加达到 82.1 %，比两项收益相加还多。

原因就在那个弯折。阵列加大使弯折右移，电池加大则用上了由此腾出的空间。

## 算例

课程电站的合成日。所有数值均为假设。

1. 负载消耗 101.2 kWh，峰值 9.4 kW。两个组串加风力机的发电量是这个能量的四分之三。
2. 2 个组串、没有电池时，自给率是 47.2 %。配 20.5 kWh 时是 63.1 %，这一天花费 7.85。
3. 超过约 34 kWh 之后，电池再大收益就不多了，因为两个组串的富余已经用完。
4. 低温下组串电压达到 749 V，而母线电压是 800 V：裕量 6.4 %。
5. 逆变器最多送出 7.90 kW，额定 10 kW；电池最大电流 18.6 A，限值 25 A。

这些是带假设参数的模型在一个合成日上的结果，不是测量值，也不是为真实场址做的设计。

## 动手试试

```sh
python labs/renewable-energy/re_design_study.py
python labs/renewable-energy/re_design_study.py --capacity 32
```

脚本只需要 Python。它从 `plant_design.py` 取电站、这一天和电价，并运行前面各课的实验。

先预测：只有一个组串时，40 kWh 的电池比 8 kWh 的电池能覆盖更多的负载吗？

## 自测

1. 某地一天用电 90 kWh，其中 54 kWh 由自己的电站供给。自给率是多少？
2. 一个组串的电压最高可达 760 V，限值是 800 V。裕量是多少？
3. 一次扫描在等间隔的五个容量上依次得到 50 %、56 %、62 %、64 % 和 64.5 %。从其中哪一个容量起再加大就收益不多了？
4. 一台额定 10 kW 的逆变器在正午会得到 12 kW。多出的部分怎么办？哪一课计算过它？
5. 为什么只用一天不足以确定真实电站的规模？

<details markdown="1"><summary>答案</summary>

1. 54 / 90 = 60 %。
2. 1 − 760/800 = 5 %。
3. 从第三个起：每档的收益从 6 个百分点降到 2 个，再降到半个。
4. 被限功率：逆变器保持在额定功率，阵列离开最大功率点。讲系统结构的那一课计算过由此损失的能量。
5. 一天说明不了冬天连续阴暗的一周、无风的一周，也说明不了负载增长的年份。真实的研究要用多年实测的负载和资源数据，而这里只有一个合成日。

</details>

## AIPE 中的应用

AIPE 还没有确定电站规模的工具；这些数字以实验脚本为准。它在同一座电站上运行前面各课的实验，电站的参数只在 [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py) 中定义一次。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 15.031J — Energy Decisions, Markets, and Policies (Spring 2012), https://ocw.mit.edu/courses/15-031j-energy-decisions-markets-and-policies-spring-2012/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[能量管理：规则调度与优化调度](/academy/renewable-energy/rule-based-and-optimal-dispatch-zh/)。

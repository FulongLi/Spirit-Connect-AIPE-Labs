---
academic_references:
- mit-22-081j-2010
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/renewable-energy/grid-integration-and-systems/pv-storage-hybrid-system.zh-CN.md
concept: pv-storage-hybrid-system
covers: []
domain: renewable-energy
en_url: /academy/renewable-energy/pv-storage-hybrid-system/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/re_hybrid_plant.py
labs:
- labs/renewable-energy/re_hybrid_plant.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: re.hybrid-systems
next_links:
- title: 能量管理：规则调度与优化调度
  url: /academy/renewable-energy/rule-based-and-optimal-dispatch-zh/
permalink: /academy/renewable-energy/pv-storage-hybrid-system-zh/
prerequisite_links:
- title: 波动性：功率爬坡、平滑与限电
  url: /academy/renewable-energy/variability-ramps-and-smoothing-zh/
- title: 电池管理：限值、均衡与充电
  url: /academy/renewable-energy/battery-management-and-charging-zh/
- title: 风力机：风中的功率与功率曲线
  url: /academy/renewable-energy/wind-turbine-power-and-control-regions-zh/
render_with_liquid: false
source_path: curriculum/renewable-energy/grid-integration-and-systems/pv-storage-hybrid-system.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 78946240c4715c7836d467ed9bced7ab36b447541ff563911f4eb0fc72c9c51b
title: 混合电站：光伏、风电与电池共用一条直流母线
track: grid-integration-and-systems
translation_status: machine-translation
translations:
  en: /academy/renewable-energy/pv-storage-hybrid-system/
  zh: /academy/renewable-energy/pv-storage-hybrid-system-zh/
zh_url: /academy/renewable-energy/pv-storage-hybrid-system-zh/
---

> 模块：`re.hybrid-systems` · 微电网与混合能源系统，第 1 课 · 难度：本科 · 建议用时：50 分钟 · 实验：`labs/renewable-energy/re_hybrid_plant.py`

电站的每个部分都各有一课。现在让它们一起运行一天。整件事只是一个方程，即直流母线的功率平衡，用上九十六次。

## 学完能做什么

- 说明直流侧耦合与交流侧耦合，并指出由哪台变换器稳住直流母线。
- 写出直流母线的功率平衡，逐步仿真一天：荷电状态和与电网的交换功率。
- 计算这一天的自给率和自发自用率，并找出哪个限值在起作用。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-plant.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-plant.zh-CN.svg" alt="一幅单线图：阵列、电池和风力机各经一台带编号的变换器接到公共直流母线，第四台变换器即逆变器从母线通向交流母线，交流母线接本地负载和电网" loading="lazy"></picture></figure>

*图 1　课程电站及其四台变换器各自的任务。*

四台变换器在母线上汇合，各有一项任务。变换器 1 把阵列保持在最大功率点，见[最大功率点跟踪：变换器如何找到并守住最大功率点](/academy/renewable-energy/maximum-power-point-tracking-zh/)。变换器 3 设定风轮的转速，见[风力机：风中的功率与功率曲线](/academy/renewable-energy/wind-turbine-power-and-control-regions-zh/)。

这两台都不管母线需要什么。逆变器，即变换器 4，才管：它把到来的功率全部送走（两个方向都可以），以此稳住直流母线的电压，见[从阵列到电网：系统结构与直流母线](/academy/renewable-energy/pv-inverter-architectures-zh/)。

剩下的是变换器 2。电池的功率是电站里唯一可以自由选择的量，能量管理就是选这个量。

## 直流侧耦合与交流侧耦合

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-coupling.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-coupling.zh-CN.svg" alt="同一条交流母线上的两幅单线图：左边阵列和电池共用一条直流母线和一台逆变器，右边两者各有自己的逆变器" loading="lazy"></picture></figure>

*图 2　阵列和电池的直流侧耦合与交流侧耦合。*

课程电站采用直流侧耦合。电池由阵列充电时不经过逆变器，一台逆变器为所有部分服务。于是它的额定功率限制了电站同一时刻能送出的全部功率。

交流侧耦合时，电池有自己的逆变器。它可以加装到已经建成的电站上，也可以装在别处。代价是，能量从阵列到电池再回到负载，要经过三次逆变器而不是一次。

## 逐步计算功率平衡

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;re13-day&quot;,&quot;id&quot;:&quot;hour-of-the-day&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;一天中的时刻&quot;,&quot;default&quot;:6,&quot;steps&quot;:[{&quot;frame&quot;:&quot;re13-day.f01&quot;,&quot;value&quot;:&quot;0 时&quot;,&quot;alt&quot;:&quot;0 时，阵列输出 0.00 kW，风力机输出 1.57 kW，负载消耗 2.55 kW。电池：放电 1.01 kW。电网：无交换。荷电状态 50 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;放电 1.01 kW&quot;],[&quot;电网&quot;,&quot;无交换&quot;],[&quot;荷电状态&quot;,&quot;50 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f02&quot;,&quot;value&quot;:&quot;2 时&quot;,&quot;alt&quot;:&quot;2 时，阵列输出 0.00 kW，风力机输出 1.33 kW，负载消耗 2.40 kW。电池：放电 1.10 kW。电网：无交换。荷电状态 43 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;放电 1.10 kW&quot;],[&quot;电网&quot;,&quot;无交换&quot;],[&quot;荷电状态&quot;,&quot;43 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f03&quot;,&quot;value&quot;:&quot;4 时&quot;,&quot;alt&quot;:&quot;4 时，阵列输出 0.00 kW，风力机输出 0.38 kW，负载消耗 2.46 kW。电池：放电 2.11 kW。电网：无交换。荷电状态 26 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;放电 2.11 kW&quot;],[&quot;电网&quot;,&quot;无交换&quot;],[&quot;荷电状态&quot;,&quot;26 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f04&quot;,&quot;value&quot;:&quot;6 时&quot;,&quot;alt&quot;:&quot;6 时，阵列输出 0.00 kW，风力机输出 0.67 kW，负载消耗 4.23 kW。电池：静置。电网：购电 3.57 kW。荷电状态 10 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;静置&quot;],[&quot;电网&quot;,&quot;购电 3.57 kW&quot;],[&quot;荷电状态&quot;,&quot;10 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f05&quot;,&quot;value&quot;:&quot;8 时&quot;,&quot;alt&quot;:&quot;8 时，阵列输出 2.97 kW，风力机输出 0.13 kW，负载消耗 6.07 kW。电池：静置。电网：购电 3.01 kW。荷电状态 10 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;静置&quot;],[&quot;电网&quot;,&quot;购电 3.01 kW&quot;],[&quot;荷电状态&quot;,&quot;10 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f06&quot;,&quot;value&quot;:&quot;10 时&quot;,&quot;alt&quot;:&quot;10 时，阵列输出 6.51 kW，风力机输出 0.37 kW，负载消耗 2.86 kW。电池：充电 3.99 kW。电网：无交换。荷电状态 20 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;充电 3.99 kW&quot;],[&quot;电网&quot;,&quot;无交换&quot;],[&quot;荷电状态&quot;,&quot;20 %&quot;]]},{&quot;frame&quot;:&quot;re13-day&quot;,&quot;value&quot;:&quot;12 时&quot;,&quot;alt&quot;:&quot;12 时，阵列输出 7.77 kW，风力机输出 0.37 kW，负载消耗 2.41 kW。电池：充电 5.70 kW。电网：无交换。荷电状态 67 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;充电 5.70 kW&quot;],[&quot;电网&quot;,&quot;无交换&quot;],[&quot;荷电状态&quot;,&quot;67 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f08&quot;,&quot;value&quot;:&quot;14 时&quot;,&quot;alt&quot;:&quot;14 时，阵列输出 6.37 kW，风力机输出 0.48 kW，负载消耗 2.55 kW。电池：静置。电网：上网 4.21 kW。荷电状态 90 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;静置&quot;],[&quot;电网&quot;,&quot;上网 4.21 kW&quot;],[&quot;荷电状态&quot;,&quot;90 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f09&quot;,&quot;value&quot;:&quot;16 时&quot;,&quot;alt&quot;:&quot;16 时，阵列输出 2.86 kW，风力机输出 1.55 kW，负载消耗 4.15 kW。电池：静置。电网：上网 0.21 kW。荷电状态 90 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;静置&quot;],[&quot;电网&quot;,&quot;上网 0.21 kW&quot;],[&quot;荷电状态&quot;,&quot;90 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f10&quot;,&quot;value&quot;:&quot;18 时&quot;,&quot;alt&quot;:&quot;18 时，阵列输出 0.00 kW，风力机输出 1.02 kW，负载消耗 8.40 kW。电池：放电 4.78 kW。电网：购电 2.67 kW。荷电状态 56 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;放电 4.78 kW&quot;],[&quot;电网&quot;,&quot;购电 2.67 kW&quot;],[&quot;荷电状态&quot;,&quot;56 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f11&quot;,&quot;value&quot;:&quot;20 时&quot;,&quot;alt&quot;:&quot;20 时，阵列输出 0.00 kW，风力机输出 2.62 kW，负载消耗 8.40 kW。电池：静置。电网：购电 5.81 kW。荷电状态 50 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;静置&quot;],[&quot;电网&quot;,&quot;购电 5.81 kW&quot;],[&quot;荷电状态&quot;,&quot;50 %&quot;]]},{&quot;frame&quot;:&quot;re13-day.f12&quot;,&quot;value&quot;:&quot;22 时&quot;,&quot;alt&quot;:&quot;22 时，阵列输出 0.00 kW，风力机输出 1.58 kW，负载消耗 4.15 kW。电池：静置。电网：购电 2.59 kW。荷电状态 50 %。&quot;,&quot;readouts&quot;:[[&quot;电池&quot;,&quot;静置&quot;],[&quot;电网&quot;,&quot;购电 2.59 kW&quot;],[&quot;荷电状态&quot;,&quot;50 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-day.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-day.zh-CN.svg" alt="一天中的两幅图：上图是阵列、风力机和负载的功率；下图是电池的功率和与电网的交换功率，一条竖线标出所选时刻" loading="lazy"></picture></figure>

*图 3　电站在合成日中的各个功率。在 AIPE 网站上可以改变时刻。*

设 $$p_b$$ 为电池在母线处的功率，放电为正，$$\eta$$ 为逆变器的效率，母线和交流侧各有一个平衡式：

$$
p_{pv} + p_w + p_b = p_{inv}
$$

$$
\eta\,p_{inv} + p_{imp} = p_{load} + p_{exp}
$$

本课的规则是最简单的一种。有富余就给电池充电，有缺额就让电池放电；只有电池收不下或给不出的部分才与电网交换。电池本身就是[把电池看成电路：开路电压、内阻与荷电状态](/academy/renewable-energy/battery-models-and-state-of-charge-zh/)中的电路，荷电状态随通过的电荷变化。

正午时阵列输出 7.77 kW，风力机输出 0.37 kW，负载消耗 2.41 kW。电池以 5.70 kW 充电，与电网没有交换。

## 荷电状态及其限值

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-soc.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-soc.zh-CN.svg" alt="一天中的荷电状态曲线：约 5 时降到下限并停到 9 时，约 13 时升到上限并停住，18 时降到一半并停住；电池被限住的时段涂了阴影" loading="lazy"></picture></figure>

*图 4　一天中的荷电状态，以及电池被限住的时段：充满、放空，或停在规则保留的电量上。*

这一天必须能够重复，所以它在哪里开始就在哪里结束：50 %。因此正午以后，规则让放电在这个水平停下。这只是多种规则中的一种：不加这一条的朴素规则会在傍晚把电池放空，第二天从下限开始。

曲线变平的地方就是限值在起作用。电池在下午有 3.5 h 是满的，这段时间的富余只能上网。从 18 h 起它停在午夜时的水平，也就是规则保留的电量，晚高峰只能靠购电。

另外两个限值在这一天从未起作用。逆变器最多只送出 7.90 kW，而它的额定功率是 10 kW；电池电流也一直低于限值。这一天的瓶颈是电池的能量，而不是它的功率。

## 自给率与自发自用率

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/renewable-energy/grid-integration-and-systems/re13-shares.zh-CN.narrow.svg"><img src="/assets/academy/renewable-energy/grid-integration-and-systems/re13-shares.zh-CN.svg" alt="负载能量的两根堆叠横条：没有电池时，一部分直接来自阵列和风力机，一部分靠购电；有电池时多出经过电池的一部分，购电减少" loading="lazy"></picture></figure>

*图 5　负载的能量从哪里来：没有电池和有电池。*

描述这样的一天有两个比率。自给率是负载中由电站自己供给的份额。自发自用率是发电量中留在本地的份额，其中上网电量折算到直流母线：

$$
\text{self-sufficiency} = 1 - \frac{E_{imp}}{E_{load}}
$$

$$
\text{self-consumption}
$$

$$
{} = 1 - \frac{E_{exp}/\eta}{E_{pv} + E_w}
$$

前者问的是本地还有多依赖电网，后者问的是自己的发电量用掉了多少。比负载大得多的电站，前者高而后者低。

## 算例

课程电站的合成日。所有数值均为假设。

1. 阵列向直流母线送出 53.1 kWh，风力机送出 24.1 kWh。负载消耗 101.2 kWh。
2. 没有电池时，购电 53.4 kWh，上网 28.5 kWh。自给率是 47.2 %。
3. 有电池时，从午夜的 50 % 回到 50 %，购电 37.3 kWh，上网 11.1 kWh。
4. 这时自给率是 63.1 %，自发自用率是 85.4 %。
5. 电池向负载搬运了 16.1 kWh，途中损失 1.2 kWh。

这些是带假设参数的模型的结果，不是测量值。

## 动手试试

```sh
python labs/renewable-energy/re_hybrid_plant.py
python labs/renewable-energy/re_hybrid_plant.py --hour 19
```

脚本只需要 Python。它从 `plant_design.py` 取电站和这一天。

先预测：19 时负载处于峰值。这时电池在放电吗？

## 自测

1. 某一时刻阵列向母线送出 6 kW，风力机送出 1 kW，电池以 3 kW 充电。进入逆变器的功率是多少？
2. 第 1 题的逆变器效率为 98 %，负载消耗 2 kW。与电网交换的功率是多少，方向如何？
3. 某地一天用电 80 kWh，购电 30 kWh。自给率是多少？
4. 它的电站在直流母线处发电 60 kWh，经效率 98 % 的逆变器上网 9.8 kWh。自发自用率是多少？
5. 课程电站的电池下午明明是满的，为什么在晚高峰帮不上忙？

<details markdown="1"><summary>答案</summary>

1. 6 kW + 1 kW − 3 kW = 4 kW。
2. 交流侧为 0.98 × 4 kW = 3.92 kW；上网 1.92 kW。
3. 1 − 30/80 = 62.5 %。
4. 上网电量折算到直流母线是 10 kWh，所以 1 − 10/60 = 83 %。
5. 规则让它在遇到第一个缺额时就放电，而它必须回到一天开始时的荷电状态。高峰到来时它已经回到那个水平。更好的规则会等一等，为此它必须知道后面几个小时的情况。

</details>

## AIPE 中的应用

AIPE 还没有仿真电站一天运行的工具；这些数字以实验脚本为准。它的各个部分就是前面各课的实验，电站只在 [`plant_design.py`](https://github.com/FulongLi/AIPE-Academy/blob/main/labs/renewable-energy/plant_design.py) 中定义一次。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- MIT 22.081J — Introduction to Sustainable Energy (Fall 2010), https://ocw.mit.edu/courses/22-081j-introduction-to-sustainable-energy-fall-2010/
- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[波动性：功率爬坡、平滑与限电](/academy/renewable-energy/variability-ramps-and-smoothing-zh/)。下一课：[能量管理：规则调度与优化调度](/academy/renewable-energy/rule-based-and-optimal-dispatch-zh/)。

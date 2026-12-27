---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/modern-grids/low-inertia-systems.zh-CN.md
concept: low-inertia-systems
covers: []
domain: power-systems
en_url: /academy/power-systems/low-inertia-systems/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_low_inertia.py
labs:
- labs/power-systems/ps_low_inertia.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.converter-dominated
next_links:
- title: 直流网络：从直流母线到高压直流输电
  url: /academy/power-systems/hvdc-and-dc-distribution-zh/
permalink: /academy/power-systems/low-inertia-systems-zh/
prerequisite_links:
- title: 构网型变换器：下垂与虚拟惯量
  url: /academy/power-systems/grid-forming-converters-zh/
- title: 输入滤波器设计及其与控制环的相互作用
  url: /academy/power-electronics/input-filter-design-and-loop-interaction-zh/
render_with_liquid: false
source_path: curriculum/power-systems/modern-grids/low-inertia-systems.zh-CN.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: cd4097bd2e3b574eebf5990135c75523ed68360f5ab2931ef04ac6268a8ff958
title: 变换器主导的电网：惯量更小，短路电流更小
track: modern-grids
translation_status: machine-translation
translations:
  en: /academy/power-systems/low-inertia-systems/
  zh: /academy/power-systems/low-inertia-systems-zh/
zh_url: /academy/power-systems/low-inertia-systems-zh/
---

<p class="academy-lesson-position">第 1 课（共 1 课）· 变换器主导的电力系统</p>

同步电机不用谁来要求，就提供两样东西：转子里的能量，以及短路时数倍于额定值的电流。跟随电网的变换器这两样都不提供。本课计算课程网络的孤岛在变换器取代同步电机的过程中失去了什么，以及靠什么补回来。

## 学完能做什么

- 计算随着变换器取代同步电机，系统的惯量和短路容量如何下降
- 预测给定变换器占比下的初始频率变化率和最低点，并说出何时需要快速响应
- 解释变换器与电网阻抗为什么会相互振荡，并列出构网型变换器、同步调相机和快速备用各自能补回什么

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-step.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-step.zh-CN.svg" alt="同样的负载阶跃之后三条频率随时间变化的曲线：变换器占的容量越多，起初下降越陡，最低点越深，三条曲线在同一时刻到达最低点；一条虚线表示占比最大而变换器快速响应的情形，它只降到大约 49.5 赫兹，然后稳定在略高一点的地方，其余曲线也稳定在那里" loading="lazy"></picture></figure>

*图 1　同样的负载阶跃之后孤岛的频率，对应三种变换器占比：没有、50 % 和 80 %，后者最低为 44.83 Hz。虚线：占比 80 % 而变换器也参与响应，最低为 49.50 Hz，稳定在 49.58 Hz。*

孤岛就是[频率控制：惯量、下垂与频率恢复](/academy/power-systems/frequency-control-and-droop-zh/)一课中的孤岛：60 kVA 的容量带 30 kW 负载，负载阶跃 10 kW。全部参数都是有代表性的假设值，每个结果都是模型结果，不是测量值。

## 一份容量，两类电源

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-island.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-island.zh-CN.svg" alt="一幅单线图：母线 2 下面挂着占容量 1 减 s 份额的同步电机、占份额 s 的变换器，以及负载和它的阶跃" loading="lazy"></picture></figure>

*图 2　模型：孤岛的容量不变，其中份额 $$s$$ 由变换器承担。变换器响应频率时，它们的下垂按自己在 48 kW 中的份额计算，即其 kVA 的 0.8 倍，这样总增益保持为 24 kW/Hz；而构网型变换器一课中的变换器，下垂按它自己的 10 kW 计算。*

这个模型是本课自己设定的，不代表任何实际系统。孤岛保持容量 $$S$$ 为 60 kVA、额定功率 48 kW 和原有负载；三者各有份额 $$s$$ 由变换器承担。

同步电机保留发电机组以自身容量为基准的数据：惯性常数 $$H$$ 为 1.0 s，下垂 4 %，调速器滞后 0.5 s，以及次暂态电抗。变换器是跟网型的，见[跟网型变换器及其锁相环](/academy/power-systems/grid-following-converter-and-pll-zh/)：没有惯量，电流受限。

## 惯量和短路容量随同步电机一起离开

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps18-share&quot;,&quot;id&quot;:&quot;converter-share&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;变换器占容量的比例&quot;,&quot;default&quot;:5,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps18-share.f01&quot;,&quot;value&quot;:&quot;0 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 0 % 时，孤岛的惯性常数为 1.00 s，负载阶跃后频率起初以 −4.17 Hz/s 的速率下降，母线 2 短路时的电流为 577 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;1.00 s&quot;],[&quot;初始频率变化率&quot;,&quot;−4.17 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;577 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f02&quot;,&quot;value&quot;:&quot;10 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 10 % 时，孤岛的惯性常数为 0.90 s，负载阶跃后频率起初以 −4.63 Hz/s 的速率下降，母线 2 短路时的电流为 530 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.90 s&quot;],[&quot;初始频率变化率&quot;,&quot;−4.63 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;530 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f03&quot;,&quot;value&quot;:&quot;20 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 20 % 时，孤岛的惯性常数为 0.80 s，负载阶跃后频率起初以 −5.21 Hz/s 的速率下降，母线 2 短路时的电流为 483 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.80 s&quot;],[&quot;初始频率变化率&quot;,&quot;−5.21 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;483 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f04&quot;,&quot;value&quot;:&quot;30 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 30 % 时，孤岛的惯性常数为 0.70 s，负载阶跃后频率起初以 −5.95 Hz/s 的速率下降，母线 2 短路时的电流为 435 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.70 s&quot;],[&quot;初始频率变化率&quot;,&quot;−5.95 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;435 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f05&quot;,&quot;value&quot;:&quot;40 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 40 % 时，孤岛的惯性常数为 0.60 s，负载阶跃后频率起初以 −6.94 Hz/s 的速率下降，母线 2 短路时的电流为 388 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.60 s&quot;],[&quot;初始频率变化率&quot;,&quot;−6.94 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;388 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share&quot;,&quot;value&quot;:&quot;50 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 50 % 时，孤岛的惯性常数为 0.50 s，负载阶跃后频率起初以 −8.33 Hz/s 的速率下降，母线 2 短路时的电流为 341 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.50 s&quot;],[&quot;初始频率变化率&quot;,&quot;−8.33 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;341 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f07&quot;,&quot;value&quot;:&quot;60 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 60 % 时，孤岛的惯性常数为 0.40 s，负载阶跃后频率起初以 −10.42 Hz/s 的速率下降，母线 2 短路时的电流为 293 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.40 s&quot;],[&quot;初始频率变化率&quot;,&quot;−10.42 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;293 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f08&quot;,&quot;value&quot;:&quot;70 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 70 % 时，孤岛的惯性常数为 0.30 s，负载阶跃后频率起初以 −13.89 Hz/s 的速率下降，母线 2 短路时的电流为 246 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.30 s&quot;],[&quot;初始频率变化率&quot;,&quot;−13.89 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;246 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f09&quot;,&quot;value&quot;:&quot;80 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 80 % 时，孤岛的惯性常数为 0.20 s，负载阶跃后频率起初以 −20.83 Hz/s 的速率下降，母线 2 短路时的电流为 199 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.20 s&quot;],[&quot;初始频率变化率&quot;,&quot;−20.83 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;199 A&quot;]]},{&quot;frame&quot;:&quot;ps18-share.f10&quot;,&quot;value&quot;:&quot;90 %&quot;,&quot;alt&quot;:&quot;变换器占容量的 90 % 时，孤岛的惯性常数为 0.10 s，负载阶跃后频率起初以 −41.67 Hz/s 的速率下降，母线 2 短路时的电流为 151 A。&quot;,&quot;readouts&quot;:[[&quot;惯性常数&quot;,&quot;0.10 s&quot;],[&quot;初始频率变化率&quot;,&quot;−41.67 Hz/s&quot;],[&quot;母线 2 的短路电流&quot;,&quot;151 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-share.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-share.zh-CN.svg" alt="三幅上下排列的图，横轴都是变换器占比：惯性常数沿直线下降，初始频率变化率沿一条越来越陡的曲线上升，短路电流沿直线下降；每幅图上有一个标记，表示某一占比" loading="lazy"></picture></figure>

*图 3　惯性常数、初始频率变化率和短路电流随变换器占比的变化。在 AIPE 网站上可以改变变换器占比。*

只有同步电机储存动能，所以以全部容量为基准的系统惯性常数 $$H_{sys}$$（单位 s）随它们的份额下降。频率那一课给出额定频率 $$f_0$$ 下负载阶跃 $$\Delta P$$（单位 W）之后频率 $$f$$（单位 Hz）的初始变化率：

$$
H_{sys} = (1-s)\,H, \qquad \frac{df}{dt} = -\frac{\Delta P\,f_0}{2\,(1-s)\,H\,S}
$$

变化率按 $$1/(1-s)$$ 增大：占比 50 % 时为 −8.33 Hz/s。母线 2 的短路电流 $$I_f$$（单位 A，有效值，周期分量，最初几个周波）由两类电源各按份额提供：

$$
I_f = (1-s)\,I_m + s\,k\,I_r
$$

$$I_m$$ 是[三相短路与短路容量](/academy/power-systems/symmetrical-fault-currents-zh/)一课中发电机组的 577 A，$$I_r$$ 是额定电流，60 kVA、线电压 400 V 时为 86.6 A，$$k$$ 是变换器的假设限值 1.2。幅值直接相加：这是上限。占比 50 % 时孤岛提供 341 A，短路容量为 236 kVA。

## 最低点，以及何时需要快速响应

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-lowest.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-lowest.zh-CN.svg" alt="两条最低频率随变换器占比变化的曲线：只靠调速器时，曲线越接近最大占比下弯得越陡；变换器快速响应时，曲线保持在 49 赫兹附近并略有上升" loading="lazy"></picture></figure>

*图 4　阶跃之后的最低频率：只靠调速器，以及变换器快速响应。只靠调速器、占比 50 % 时，额定 24 kW 的同步电机稳态要出 25 kW，峰值要出 29.9 kW；占比 90 % 时，额定 4.8 kW，却要出 13 kW 和 17.9 kW。*

假设只有调速器响应：它们的下垂增益和惯量一样随同步电机的份额缩小，所以响应的形状不变，幅度按 $$1/(1-s)$$ 放大。在任何占比下，最低点都出现在 0.41 s 之后：占比 50 % 时为 47.93 Hz，占比 80 % 时为 44.83 Hz，占比 90 % 时为 39.66 Hz，而这个线性模型没有限幅。这些是模型给出的数值，不是这个孤岛能够到达的状态：它的同步电机会先到达出力极限，而这正是要说明的问题。

如果频率在调速器动作之前就会离开允许范围，就需要快速响应。按初始变化率计算，频率下降 1 Hz（只是比较用的尺度，不是任何导则的限值）在没有变换器时需要 0.24 s，占比 90 % 时只需 0.024 s。调速器滞后是 0.5 s。

现在让变换器按自己在 48 kW 中的份额加上课程设计的 4 % 下垂，没有滞后。初始变化率不变：下垂响应的是偏差，而起初还没有偏差。最低点升到占比 50 % 时的 49.35 Hz 和占比 90 % 时的 49.54 Hz。

## 变换器与电网阻抗

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-loop.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-loop.zh-CN.svg" alt="一幅框图：变换器按给定值输出的电流进入一个求和点，表示电网阻抗的方框把它变成端口电压，电压经过表示变换器阻抗倒数的方框回到求和点，在那里被减去" loading="lazy"></picture></figure>

*图 5　变换器与电网构成一个环路：环路的增益是两个阻抗之比。*

[输入滤波器设计及其与控制环的相互作用](/academy/power-electronics/input-filter-design-and-loop-interaction-zh/)一课把滤波器的输出阻抗与稳压变换器的输入阻抗相比较。这里电网阻抗 $$Z_g$$（单位 Ω）处在滤波器的位置，变换器端口的阻抗 $$Z_c$$（单位 Ω）处在另一个位置。

在 $$\lvert Z_g \rvert$$ 远小于 $$\lvert Z_c \rvert$$ 的地方，变换器感觉不到电网。但在控制保持功率不变的频段，变换器像一个负电阻，锁相环又加重了这一点，见[弱电网与短路比](/academy/power-systems/weak-grids-and-short-circuit-ratio-zh/)。在 $$Z_g/Z_c$$ 达到一而相位余量太小的地方，两者就会相互振荡。

同步电机使 $$Z_g$$ 保持很小：在母线 2 后面，它们的次暂态电抗在没有变换器时为 0.40 Ω，占比 90 % 时为 4.00 Ω。实验脚本不计算振荡：课程设计中没有滤波器和控制器的参数。

## 靠什么补回来

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps18-remedies.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps18-remedies.zh-CN.svg" alt="一张图表，四行分别是惯量、短路电流、电压源和持续功率，共三列：构网型变换器在自身限度内提供全部四项；同步调相机除持续功率外都能提供；快速备用只提供持续功率，并受其能量限制" loading="lazy"></picture></figure>

*图 6　构网型变换器、同步调相机和快速备用各自能补回什么。如果每台变换器都带有课程设计的 2 s 虚拟惯量，占比 90 % 时的初始变化率就是 −2.19 Hz/s。*

构网型变换器是控制中带有惯量的电压源，见[构网型变换器：下垂与虚拟惯量](/academy/power-systems/grid-forming-converters-zh/)。它也能降低 $$Z_g$$，但只在电流限值以内。

同步调相机是没有原动机的同步电机：有真实的惯量、真实的短路电流，是一个电压源，但没有持续功率。快速备用是跟随所测频率的功率：它抬高最低点，但不改变初始变化率。课程设计中没有调相机，所以图 6 没有经过计算。

## 算例

没有变换器的孤岛，与变换器占 90 % 的孤岛；所有数值都是假设值。

1. 已知：60 kVA，在 50 Hz 下负载阶跃 10 kW，同步电机的惯性常数为 1.0 s。
2. 占比 90 % 时同步电机只占容量的 10 %：以 60 kVA 为基准为 0.10 s。
3. 初始变化率，10 kW × 50 Hz 除以 2 × 1.0 s × 60 kVA：没有变换器时为 −4.17 Hz/s，占比 90 % 时为 −41.67 Hz/s。
4. 按这个变化率，频率下降 1 Hz 只需 0.024 s。
5. 母线 2 的短路电流：全部作为同步电机时为 577 A，全部作为变换器时为 103.9 A，占比 90 % 时为 151 A。
6. 只靠调速器时的最低点：没有变换器时为 48.97 Hz；占比 90 % 时线性模型给出 39.66 Hz，这个孤岛到不了这个状态。
7. 加上变换器的下垂：49.54 Hz。

以上是由假设数据得到的模型结果，不是测量值。

## 动手试试

```sh
python labs/power-systems/ps_low_inertia.py
python labs/power-systems/ps_low_inertia.py --step 5e3
python labs/power-systems/ps_low_inertia.py --fall 0.5
```

脚本只需要 Python。

先预测：第二条命令把负载阶跃改为 5 kW。图 3 的三个量中哪些会变？

## 自测

1. 70 % 的容量由变换器承担。求系统的惯性常数、10 kW 阶跃后的初始频率变化率，以及母线 2 的短路电流。
2. 没有变换器时，频率的最低点比 50 Hz 低 1.03 Hz。只有调速器响应。不做仿真，求占比 60 % 时的最低点。
3. 变换器是构网型的，并以它们所占的容量为基准带有 2 s 的虚拟惯量。求占比 50 % 和 90 % 时系统的惯性常数和初始变化率。
4. 变换器用没有任何滞后的下垂响应频率。初始变化率为什么不变？什么才能改变它？
5. 占比 90 % 时，同步电机在母线 2 提供的短路容量是变换器容量的 0.74 倍；占比 50 % 时是 6.67 倍。图 5 中哪个阻抗变了？这为什么使振荡更容易发生？

<details markdown="1"><summary>答案</summary>

1. $$0.3 \times 1.0$$ = 0.30 s。$$-10 \times 50/(2 \times 0.30 \times 60)$$ = −13.89 Hz/s。$$0.3 \times 577 + 0.7 \times 103.9$$ = 246 A。
2. 惯量和下垂增益都缩小到原来的 0.4，所以每个偏差都按 $$1/0.4$$ 放大：比 50 Hz 低 2.58 Hz，即 47.42 Hz，出现的时刻与原来相同。
3. 占比 50 % 时：$$0.5 \times 1.0 + 0.5 \times 2$$ = 1.50 s，−2.78 Hz/s。占比 90 % 时：1.90 s，−2.19 Hz/s。变化率比同步电机单独运行时的 −4.17 Hz/s 还小，因为课程设计的虚拟惯量比同步电机的惯量大。
4. 下垂按偏差的大小给出功率，而阶跃刚发生时偏差还是零：整个阶跃都取自动能。只有不等偏差出现就放出的储能才能改变初始变化率：转子，或者构网型变换器。
5. 电网阻抗 $$Z_g$$：母线 2 后面的次暂态电抗从 0.80 Ω 增大到 4.00 Ω。比值 $$Z_g/Z_c$$ 随之增大，在变换器不是无源的频段内更接近一。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具计算系统的惯量或短路容量。课程设计写在 `labs/power-systems/network_design.py` 中；按份额划分的模型是本课自己设定的。

## 参考资料

本课由它所依据的各课推导而来；没有转载任何外部资料，学习本课也不需要外部资料。

上一课：[构网型变换器：下垂与虚拟惯量](/academy/power-systems/grid-forming-converters-zh/)。下一课：[直流网络：从直流母线到高压直流输电](/academy/power-systems/hvdc-and-dc-distribution-zh/)。

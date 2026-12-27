---
academic_references:
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/network-analysis/overcurrent-protection-and-coordination.zh-CN.md
concept: overcurrent-protection-and-coordination
covers: []
domain: power-systems
en_url: /academy/power-systems/overcurrent-protection-and-coordination/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_protection.py
labs:
- labs/power-systems/ps_protection.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.protection
next_links:
- title: 摇摆方程与等面积定则
  url: /academy/power-systems/swing-equation-and-equal-area-criterion-zh/
permalink: /academy/power-systems/overcurrent-protection-and-coordination-zh/
prerequisite_links:
- title: 三相短路与短路容量
  url: /academy/power-systems/symmetrical-fault-currents-zh/
- title: 不对称故障：单相接地、两相短路与两相接地
  url: /academy/power-systems/unbalanced-faults-zh/
render_with_liquid: false
source_path: curriculum/power-systems/network-analysis/overcurrent-protection-and-coordination.zh-CN.md
source_revision: 3e7d2ce374f51a185b99087f741dae169391d450
source_sha256: a1d23bda15668651c1b8a60d727e6a84141ec3be4c48db5c6c74d26ccbe03244
title: 过电流保护：发现故障并按顺序切除
track: network-analysis
translation_status: machine-translation
translations:
  en: /academy/power-systems/overcurrent-protection-and-coordination/
  zh: /academy/power-systems/overcurrent-protection-and-coordination-zh/
zh_url: /academy/power-systems/overcurrent-protection-and-coordination-zh/
---

<p class="academy-lesson-position">第 1 课（共 1 课）· 保护与继电</p>

故障必须尽快切除，而且只应让故障部分停电。本课整定课程网络中的两台过电流继电器，使靠近故障的一台切除故障，另一台作为后备等待。

## 学完能做什么

- 说出保护要完成什么任务，并说出它的组成部分：互感器、继电器、断路器、熔断器。
- 在最大负载电流与最小短路电流之间选定动作电流，并按时间级差整定两台串联的反时限继电器。
- 解释由变换器供电的故障为什么可能低于动作电流，并说出改用什么方法。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps10-parts.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps10-parts.zh-CN.svg" alt="一幅自上而下的单线图：电网、母线 1、断路器、变压器 T1、电流互感器及其继电器（继电器使母线 2 进线的断路器跳闸），然后是母线 2；电缆 A 从母线 2 引出，经第二只电流互感器、继电器和断路器通向母线 3，母线 3 上负载前面装有熔断器；电缆 B 通向变换器" loading="lazy"></picture></figure>

*图 1　课程网络的保护：两台串联的继电器，各有自己的电流互感器和断路器，负载处还有一只熔断器。*

保护必须发现每一个故障，只切除故障部分而不切除别的，并且要赶在电流造成损坏之前完成。

互感器（这里是电流互感器）按比例给出线路电流的一个小副本。继电器把这个副本与自己的整定值比较；继电器发出跳闸命令时，断路器切断电流。熔断器把这三件事合在一个元件里：便宜、动作快，但不能整定，熔断后必须更换。

这个网络和每一个整定值都是有代表性的假设值：它们不代表任何实际场站，也不遵循任何标准。每个结果都是模型结果，不是测量值。

## 动作电流介于负载与故障之间

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps10-window.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps10-window.zh-CN.svg" alt="电流对数刻度上的两行，每台继电器一行：左边是负载电流的条形，动作电流处有一个标记，右边远处是短路电流的条形" loading="lazy"></picture></figure>

*图 2　两台继电器的负载电流、动作电流和短路电流，均为 400 V 侧的相电流有效值。*

线路电流的有效值 $$I$$ 超过动作电流 $$I_p$$（单位都是 A）时，过电流继电器启动。在最大负载电流 $$I_{load}$$ 下它必须不动，在最小短路电流 $$I_{fault}$$ 下它必须启动：

$$
I_{load} < I_p < I_{fault}
$$

电缆 A 的电流最大为 64.2 A，即额定电压下的负载电流；母线 2 进线的电流最大为 T1 的额定电流 144.3 A。两个动作电流是 100 A 和 180 A。

最小的短路电流并不是三相短路电流。在母线 3，[不对称故障](/academy/power-systems/unbalanced-faults-zh/)一课得到单相接地为 0.76 kA，而[三相短路与短路容量](/academy/power-systems/symmetrical-fault-currents-zh/)一课得到 1.31 kA；母线 2 的三相短路电流为 3.22 kA。

## 电流越大，等待越短的继电器

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps10-law.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps10-law.zh-CN.svg" alt="对数刻度上两条动作时间随动作电流倍数下降的曲线；下面一条与上面一条形状相同" loading="lazy"></picture></figure>

*图 3　假设的继电器规律，对应两个时间整定系数。*

电流超过动作电流，并不说明故障在哪里。因此反时限继电器在跳闸前先等待，电流越大等待越短。课程设计为两台继电器假设了同一条规律，它不取自任何标准：

$$
t = TMS \cdot \frac{A}{M^{B} - 1}, \qquad M = \frac{I}{I_p}
$$

其中 $$t$$ 是动作时间（s），$$M$$ 是电流相对动作电流的倍数，$$A$$ = 10 s，$$B$$ = 1。时间整定系数 $$TMS$$ 是一个无单位的数，它按同一比例缩放所有时间。$$M$$ = 1 及以下时继电器永不动作。

## 两台串联的继电器

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps10-grading&quot;,&quot;id&quot;:&quot;fault-current&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;流过两台继电器的短路电流&quot;,&quot;default&quot;:6,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps10-grading.f01&quot;,&quot;value&quot;:&quot;150 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 150 A 的短路电流：电缆 A 的继电器动作时间为 7.253 s；进线继电器：不动作；时间级差：不适用；低于进线继电器的动作电流 180 A。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;7.253 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;不动作&quot;],[&quot;两者之间的时间级差&quot;,&quot;不适用&quot;]]},{&quot;frame&quot;:&quot;ps10-grading.f02&quot;,&quot;value&quot;:&quot;200 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 200 A 的短路电流：电缆 A 的继电器动作时间为 3.627 s；进线继电器：33.865 s；时间级差：30.239 s；满足 0.3 s 的时间级差。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;3.627 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;33.865 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;30.239 s&quot;]]},{&quot;frame&quot;:&quot;ps10-grading.f03&quot;,&quot;value&quot;:&quot;300 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 300 A 的短路电流：电缆 A 的继电器动作时间为 1.813 s；进线继电器：5.644 s；时间级差：3.831 s；满足 0.3 s 的时间级差。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;1.813 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;5.644 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;3.831 s&quot;]]},{&quot;frame&quot;:&quot;ps10-grading.f04&quot;,&quot;value&quot;:&quot;450 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 450 A 的短路电流：电缆 A 的继电器动作时间为 1.036 s；进线继电器：2.509 s；时间级差：1.472 s；满足 0.3 s 的时间级差。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;1.036 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;2.509 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;1.472 s&quot;]]},{&quot;frame&quot;:&quot;ps10-grading.f05&quot;,&quot;value&quot;:&quot;650 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 650 A 的短路电流：电缆 A 的继电器动作时间为 0.659 s；进线继电器：1.441 s；时间级差：0.782 s；满足 0.3 s 的时间级差。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;0.659 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;1.441 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;0.782 s&quot;]]},{&quot;frame&quot;:&quot;ps10-grading.f06&quot;,&quot;value&quot;:&quot;900 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 900 A 的短路电流：电缆 A 的继电器动作时间为 0.453 s；进线继电器：0.941 s；时间级差：0.487 s；满足 0.3 s 的时间级差。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;0.453 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;0.941 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;0.487 s&quot;]]},{&quot;frame&quot;:&quot;ps10-grading&quot;,&quot;value&quot;:&quot;1300 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 1300 A 的短路电流：电缆 A 的继电器动作时间为 0.302 s；进线继电器：0.605 s；时间级差：0.303 s；满足 0.3 s 的时间级差。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;0.302 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;0.605 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;0.303 s&quot;]]},{&quot;frame&quot;:&quot;ps10-grading.f08&quot;,&quot;value&quot;:&quot;1800 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 1800 A 的短路电流：电缆 A 的继电器动作时间为 0.213 s；进线继电器：0.418 s；时间级差：0.205 s；小于要求的时间级差 0.3 s。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;0.213 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;0.418 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;0.205 s&quot;]]},{&quot;frame&quot;:&quot;ps10-grading.f09&quot;,&quot;value&quot;:&quot;2400 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 2400 A 的短路电流：电缆 A 的继电器动作时间为 0.158 s；进线继电器：0.305 s；时间级差：0.147 s；小于要求的时间级差 0.3 s。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;0.158 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;0.305 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;0.147 s&quot;]]},{&quot;frame&quot;:&quot;ps10-grading.f10&quot;,&quot;value&quot;:&quot;3200 A&quot;,&quot;alt&quot;:&quot;两台继电器流过 3200 A 的短路电流：电缆 A 的继电器动作时间为 0.117 s；进线继电器：0.224 s；时间级差：0.107 s；小于要求的时间级差 0.3 s。&quot;,&quot;readouts&quot;:[[&quot;电缆 A 的继电器动作时间&quot;,&quot;0.117 s&quot;],[&quot;进线继电器动作时间&quot;,&quot;0.224 s&quot;],[&quot;两者之间的时间级差&quot;,&quot;0.107 s&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps10-grading.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps10-grading.zh-CN.svg" alt="对数刻度上两条动作时间随短路电流下降的曲线，进线继电器的曲线在电缆 A 继电器的曲线上方；一条虚线标出一个短路电流，每条曲线上的一个点标出两个动作时间" loading="lazy"></picture></figure>

*图 4　两台继电器的动作时间随两者共同流过的短路电流的变化。在 AIPE 网站上可以改变短路电流。*

只有电网供电时，电缆 A 上的故障使同一个电流流过两台继电器；母线 2 的发电机组或变换器的 19.2 A 只会加到电缆 A 的继电器上。电缆 A 的继电器必须先跳闸；进线继电器是它的后备，要多等一个时间级差，这里假设为 0.3 s。时间级差用来覆盖断路器分闸所需的时间和两台继电器的误差。

课程设计没有给出电缆 A 继电器的时间整定系数。本课要求它在母线 3 三相短路时经过一个时间级差后动作，这样下面的熔断器还有配合的余地。

## 时间级差在哪里最小

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps10-margin.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps10-margin.zh-CN.svg" alt="两条时间级差随短路电流下降的曲线，虚线是要求的时间级差：下面一条在大电流处降到虚线以下，上面一条始终在虚线以上" loading="lazy"></picture></figure>

*图 5　在电缆 A 的短路电流范围内，两台继电器之间的时间级差，对应进线继电器的两种整定。*

对这条规律和这组整定值，电流增大时两条曲线都下降，它们之间的距离也随之缩小：时间级差是若干个 $$1/(M - 1)$$ 项之差。按母线 3 的故障保证时间级差的整定，在紧靠电缆 A 继电器后面的故障（3.22 kA）下只剩 0.107 s。

规则是：在两台继电器共同流过的最大短路电流处检查时间级差，并在那里整定。代价是末端故障切除得更慢：这时进线继电器对母线 3 的故障要等 1.12 s。

## 由变换器供电的故障

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps10-island.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps10-island.zh-CN.svg" alt="电流对数刻度上的五个点：仅由变换器供电的故障紧挨在变换器额定电流的右边，两者都落在低于两个动作电流的阴影带内；电网供电的最小短路电流在右边远处" loading="lazy"></picture></figure>

*图 6　仅由变换器供电的故障，与变换器的额定电流、两个动作电流以及电网供电的最小短路电流的对比。*

以上一切都建立在短路电流是负载电流许多倍的前提上。变换器做不到这一点：它的开关器件承受不了比额定电流大很多的电流，所以控制器要限制电流，这里假设限制在额定电流的 1.2 倍：19.2 A，而满载时为 16.0 A。

断开母线 1 处的断路器，让变换器单独给孤岛供电。这时电缆 A 上的故障只有这 19.2 A，远低于两个动作电流，两台继电器都不动作。

这样的网络要靠故障的其他特征来保护。基于电压的保护根据电压的跌落动作，方向保护根据故障功率的方向动作。差动保护比较元件两端的电流，这需要通信。

## 算例

两台继电器采用假设的规律；短路电流是 400 V 侧由电网供电的有效值。

1. 动作电流：电缆 A 为 100 A，进线为 180 A。最小短路电流是母线 3 单相接地的 0.765 kA，高于两者。
2. 母线 3 三相短路：1.309 kA。要求电缆 A 的继电器在此经过 0.3 s 动作，由规律得到时间整定系数 0.363。
3. 要求进线继电器经过 0.6 s 动作：它的时间整定系数为 0.376。
4. 在 3.218 kA（母线 2 处的故障）下校验：时间级差只有 0.107 s，太短。单相接地时为 0.61 s。
5. 改在 3.218 kA 处整定，进线继电器需要 0.703，对母线 3 的故障经过 1.12 s 动作。
6. 孤岛，仅有变换器：19.2 A。两台继电器都不动作。

发电机组能否在这些继电器动作所需的时间内保持同步，见[摇摆方程与等面积定则](/academy/power-systems/swing-equation-and-equal-area-criterion-zh/)。

这是由假设数据得到的模型结果，不是测量值。

## 动手试试

```sh
python labs/power-systems/ps_protection.py
python labs/power-systems/ps_protection.py --feeder-time 0.2
python labs/power-systems/ps_protection.py --cable-a-length 800 --no-sweep
```

脚本只需要 Python。

先预测：第三条命令把电缆 A 加长一倍（这是对课程设计的一种变化），并仍在母线 3 处整定。母线 2 处故障时的时间级差是变大还是变小？

## 自测

1. 一台采用假设规律的继电器，动作电流为 100 A，时间整定系数为 0.5。电流为 600 A 时它经过多长时间动作？
2. 电缆 A 继电器的动作电流是最大负载电流的多少倍？最小短路电流又是这个动作电流的多少倍？
3. 时间整定系数为 0.363 和 0.376 时，对 3.218 kA 的故障，两台继电器各在什么时候动作？时间级差是多少？
4. 要求电缆 A 的继电器在母线 3 三相短路时经过 0.2 s 动作。求在该处保持 0.3 s 时间级差的两个时间整定系数。
5. 在仅由变换器供电的孤岛中，为什么两台继电器都不动作？这样的网络可以用什么来保护？

<details markdown="1"><summary>答案</summary>

1. $$M$$ = 6，所以 $$t = 0.5 \times 10/(6 - 1)$$ = 1.0 s。
2. $$100/64.2$$ = 1.56，$$764.6/100$$ = 7.6，其中单相接地短路电流为 764.6 A。
3. $$M$$ 为 32.18 和 17.88。电缆 A 的继电器经过 0.116 s 动作，进线继电器经过 0.223 s 动作：时间级差为 0.107 s。
4. 在 1.309 kA 下，$$M$$ 为 13.09 和 7.27。两个整定系数为 $$0.2 \times 12.09/10$$ = 0.242 和 $$0.5 \times 6.27/10$$ = 0.314。
5. 变换器把电流限制在 19.2 A，这是它额定电流 16.0 A 的 1.2 倍，是较低动作电流的 0.19 倍。根据电压、故障功率的方向或元件两端电流之差动作的保护不需要大电流。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具整定继电器或校验它们的配合。`labs/power-systems/network_design.py` 记录这些整定值。

## 参考资料

延伸阅读；本课没有转载以下任何内容。

- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[不对称故障：单相接地、两相短路与两相接地](/academy/power-systems/unbalanced-faults-zh/)。下一课：[摇摆方程与等面积定则](/academy/power-systems/swing-equation-and-equal-area-criterion-zh/)。

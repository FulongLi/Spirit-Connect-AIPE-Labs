---
academic_references:
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/machines-and-transformers/synchronous-generator-in-the-network.zh-CN.md
concept: synchronous-generator-in-the-network
covers: []
domain: power-systems
en_url: /academy/power-systems/synchronous-generator-in-the-network/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_generator.py
labs:
- labs/power-systems/ps_generator.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.machines
next_links:
- title: 潮流问题与节点导纳矩阵
  url: /academy/power-systems/power-flow-problem-and-bus-admittance-zh/
permalink: /academy/power-systems/synchronous-generator-in-the-network-zh/
prerequisite_links:
- title: 标幺制下的电网：从单线图到阻抗图
  url: /academy/power-systems/per-unit-network-and-single-line-diagram-zh/
- title: 相量、阻抗与交流功率
  url: /academy/foundations/phasors-impedance-and-ac-power-zh/
render_with_liquid: false
source_path: curriculum/power-systems/machines-and-transformers/synchronous-generator-in-the-network.zh-CN.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: 3ad17038a2081098ff6360d0bfcc5d19911386c9a7c3d637d18c2627586d3cf8
title: 电网中的同步发电机：电抗后的电动势
track: machines-and-transformers
translation_status: machine-translation
translations:
  en: /academy/power-systems/synchronous-generator-in-the-network/
  zh: /academy/power-systems/synchronous-generator-in-the-network-zh/
zh_url: /academy/power-systems/synchronous-generator-in-the-network-zh/
---

<p class="academy-lesson-position">第 1 课（共 1 课）· 电力系统中的电机</p>

电网的电压来自发电机。本课把同步发电机简化成足以回答电网问题的最简单模型，即电抗后面的一个电压，并从这个模型读出它的功率、励磁和运行极限。

## 学完能做什么

- 把隐极发电机表示为同步电抗后的电动势，并画出给定 P 和 Q 下的相量图。
- 推导功角特性，并说出原动机和励磁各自控制什么。
- 画出 P-Q 平面上的运行极限，并说出在短路计算、稳定计算和稳态计算中分别用哪个电抗代表这台电机。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/machines-and-transformers/ps04-circuit.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/machines-and-transformers/ps04-circuit.zh-CN.svg" alt="一个电路：交流电压源即电动势 E，与同步电抗串联，电抗中流过电流 I；右边是电机接在母线 2 上的两个端子，端子之间是端电压 V" loading="lazy"></picture></figure>

*图 1　从电网看同步发电机的一相：同步电抗后面的电动势。*

同步发电机与电网同步旋转。它的励磁绕组通入直流电流，在定子绕组中感应出电压，即电动势 $$E$$，单位 V。电动势与端子之间是同步电抗 $$x_d$$，单位 Ω，它概括了定子电流对磁场的作用。

这就是本课的模型：隐极转子，一个电抗，不计电阻。设端电压为 $$V$$，电机输出的电流为 $$I$$，都用[相量、阻抗与交流功率](/academy/foundations/phasors-impedance-and-ac-power-zh/)中的相量表示：

$$
E = V + j x_d I
$$

这台电机是课程网络的发电机组 G：60 kVA、400 V，以自身额定容量为基准 $$x_d$$ = 1.8 pu。它的参数是有代表性的假设值，不是任何厂家的数据。本课以这个额定容量为基准用标幺值计算，母线 2 处的 $$V$$ = 1 pu 由电网保持。

## 相量图

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps04-phasor&quot;,&quot;id&quot;:&quot;emf&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;发电机组的电动势（励磁）&quot;,&quot;default&quot;:7,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps04-phasor.f01&quot;,&quot;value&quot;:&quot;1.50 pu&quot;,&quot;alt&quot;:&quot;电动势 1.50 pu，功率 48 kW：功角 73.7°，定子电流 74.7 A；发电机吸收无功，−19.3 kvar。&quot;,&quot;readouts&quot;:[[&quot;功角&quot;,&quot;73.7°&quot;],[&quot;无功功率&quot;,&quot;−19.3 kvar&quot;],[&quot;定子电流&quot;,&quot;74.7 A&quot;]]},{&quot;frame&quot;:&quot;ps04-phasor.f02&quot;,&quot;value&quot;:&quot;1.60 pu&quot;,&quot;alt&quot;:&quot;电动势 1.60 pu，功率 48 kW：功角 64.2°，定子电流 70.8 A；发电机吸收无功，−10.1 kvar。&quot;,&quot;readouts&quot;:[[&quot;功角&quot;,&quot;64.2°&quot;],[&quot;无功功率&quot;,&quot;−10.1 kvar&quot;],[&quot;定子电流&quot;,&quot;70.8 A&quot;]]},{&quot;frame&quot;:&quot;ps04-phasor.f03&quot;,&quot;value&quot;:&quot;1.75 pu&quot;,&quot;alt&quot;:&quot;电动势 1.75 pu，功率 48 kW：功角 55.4°，定子电流 69.3 A；发电机几乎不交换无功，−0.2 kvar。&quot;,&quot;readouts&quot;:[[&quot;功角&quot;,&quot;55.4°&quot;],[&quot;无功功率&quot;,&quot;−0.2 kvar&quot;],[&quot;定子电流&quot;,&quot;69.3 A&quot;]]},{&quot;frame&quot;:&quot;ps04-phasor.f04&quot;,&quot;value&quot;:&quot;1.90 pu&quot;,&quot;alt&quot;:&quot;电动势 1.90 pu，功率 48 kW：功角 49.3°，定子电流 70.2 A；发电机发出无功，8.0 kvar。&quot;,&quot;readouts&quot;:[[&quot;功角&quot;,&quot;49.3°&quot;],[&quot;无功功率&quot;,&quot;8.0 kvar&quot;],[&quot;定子电流&quot;,&quot;70.2 A&quot;]]},{&quot;frame&quot;:&quot;ps04-phasor.f05&quot;,&quot;value&quot;:&quot;2.05 pu&quot;,&quot;alt&quot;:&quot;电动势 2.05 pu，功率 48 kW：功角 44.6°，定子电流 72.7 A；发电机发出无功，15.3 kvar。&quot;,&quot;readouts&quot;:[[&quot;功角&quot;,&quot;44.6°&quot;],[&quot;无功功率&quot;,&quot;15.3 kvar&quot;],[&quot;定子电流&quot;,&quot;72.7 A&quot;]]},{&quot;frame&quot;:&quot;ps04-phasor.f06&quot;,&quot;value&quot;:&quot;2.20 pu&quot;,&quot;alt&quot;:&quot;电动势 2.20 pu，功率 48 kW：功角 40.9°，定子电流 76.3 A；发电机发出无功，22.1 kvar。&quot;,&quot;readouts&quot;:[[&quot;功角&quot;,&quot;40.9°&quot;],[&quot;无功功率&quot;,&quot;22.1 kvar&quot;],[&quot;定子电流&quot;,&quot;76.3 A&quot;]]},{&quot;frame&quot;:&quot;ps04-phasor.f07&quot;,&quot;value&quot;:&quot;2.35 pu&quot;,&quot;alt&quot;:&quot;电动势 2.35 pu，功率 48 kW：功角 37.8°，定子电流 80.6 A；发电机发出无功，28.6 kvar。&quot;,&quot;readouts&quot;:[[&quot;功角&quot;,&quot;37.8°&quot;],[&quot;无功功率&quot;,&quot;28.6 kvar&quot;],[&quot;定子电流&quot;,&quot;80.6 A&quot;]]},{&quot;frame&quot;:&quot;ps04-phasor&quot;,&quot;value&quot;:&quot;2.53 pu&quot;,&quot;alt&quot;:&quot;电动势 2.53 pu，功率 48 kW：功角 34.7°，定子电流 86.6 A；发电机发出无功，36.0 kvar。&quot;,&quot;readouts&quot;:[[&quot;功角&quot;,&quot;34.7°&quot;],[&quot;无功功率&quot;,&quot;36.0 kvar&quot;],[&quot;定子电流&quot;,&quot;86.6 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/machines-and-transformers/ps04-phasor.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/machines-and-transformers/ps04-phasor.zh-CN.svg" alt="相量图：端电压 V 沿参考轴，电流 I 滞后于它，电抗上的电压接在 V 的末端并与电流垂直，电动势 E 使相量链闭合，超前 V 一个功角" loading="lazy"></picture></figure>

*图 2　发电机组在额定点的相量图。在 AIPE 网站上可以改变电动势。*

把 $$V$$ 画在参考轴上。电抗上的电压 $$j x_d I$$ 接在 $$V$$ 的末端，与电流垂直，$$E$$ 使相量链闭合。$$E$$ 超前 $$V$$ 的角度 $$\delta$$ 就是功角。

在额定点，G 以滞后的功率因数 0.8 输出 48 kW：$$E$$ 为 2.53 pu，功角为 34.7°。功率不变而励磁减弱时，$$E$$ 的末端沿一条水平线滑动，因为它的高度等于 $$x_d$$ 乘以电流的有功分量；功角随之增大。

到 1.50 pu 时功角为 73.7°，发电机吸收 19.3 kvar，而原来是发出 36.0 kvar。

## 功率与功角

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/machines-and-transformers/ps04-power-angle.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/machines-and-transformers/ps04-power-angle.zh-CN.svg" alt="功率随功角从 0 到 180 度变化的两条半个正弦波，一条对应额定电动势，较低的一条对应较弱的电动势；虚线标出原动机的功率，每条曲线上有一个点表示与它相交之处" loading="lazy"></picture></figure>

*图 3　两个电动势值下有功功率随功角的变化。*

$$E$$ 的末端的高度是 $$E\sin\delta$$，沿参考轴的距离是 $$E\cos\delta$$。这两个量给出端子处的有功功率 $$P$$ 和无功功率 $$Q$$：

$$
P = \frac{E V}{x_d}\sin\delta, \qquad Q = \frac{E V\cos\delta - V^2}{x_d}
$$

原动机决定 $$P$$：转矩越大，转子越往前，$$\delta$$ 增大到电功率与之平衡为止。励磁决定 $$E$$，从而决定 $$Q$$。

给定电动势时，最大功率为 $$E V / x_d$$，出现在 90°。超过它之后，功角再大，功率反而减小，电机失去同步。额定电动势下它是 84.3 kW；1.50 pu 时是 50.0 kW，只比 48 kW 高出一点。

## P-Q 平面上的极限

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/machines-and-transformers/ps04-limits.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/machines-and-transformers/ps04-limits.zh-CN.svg" alt="有功功率与无功功率的平面：允许运行的区域由励磁电流的圆弧、原动机的水平线和静态稳定的竖线围成；定子电流的圆只在额定点与它相切，在那里与励磁圆弧和水平线相交" loading="lazy"></picture></figure>

*图 4　限制发电机组运行点的各条界线，以及额定点的位置。*

有四条极限。定子绕组最多承受额定电流：以原点为圆心、60 kVA 的圆。励磁绕组最多承受额定电动势所对应的电流：以 $$Q = -V^2/x_d$$ 为圆心、半径为 $$E V/x_d$$ 的圆。

原动机最多给出 48 kW：一条水平线。功角还要小于 90°，在这个模型里就是吸收 33.3 kvar 处的一条竖线。

在这里，围出运行区域的是励磁圆弧、原动机的水平线和稳定线。定子电流的圆只在额定点碰到这个区域，三条极限在那里相交。原动机更大的电机会先碰到定子极限。

## 三个电抗和一个惯性常数

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/machines-and-transformers/ps04-reactances.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/machines-and-transformers/ps04-reactances.zh-CN.svg" alt="三条水平条形：次暂态电抗最小，用于短路计算；暂态电抗用于稳定计算；同步电抗最大，用于稳态计算" loading="lazy"></picture></figure>

*图 5　发电机组的三个电抗以及各自用于哪一类计算。*

同步电抗只在稳态下成立。短路后的最初几个周波里，转子中的磁通来不及变化，电机相当于一个小得多的电抗后面的电压：这个电抗是次暂态电抗 $$x_d''$$，这里为 0.15 pu。在随后的摇摆过程中，代表电机的是暂态电抗 $$x_d'$$，这里为 0.25 pu。

这两个电抗后面的电压，都是事件发生前一刻该电抗后面的电压。它接近端电压，与 $$x_d$$ 后面的 2.53 pu 相去甚远。

所以短路计算用 $$x_d''$$，稳定计算用 $$x_d'$$，稳态计算用 $$x_d$$。转子加速或减速的快慢由惯性常数 $$H$$（单位 s）决定：它等于额定转速下旋转质量的动能 $$W_k$$（单位 J）除以额定视在功率 $$S_r$$（单位 VA）：

$$
H = \frac{W_k}{S_r}
$$

取 1.0 s 时，G 储存 60 kJ。

## 算例

母线 2 上的发电机组 G，以它自身的 60 kVA 为基准用标幺值计算；全部数值都是假设值。

1. 它以滞后的功率因数 0.8 输出 48 kW：$$P$$ = 0.8 pu，$$Q$$ = 0.6 pu，即发出 36.0 kvar。
2. 视在功率等于额定容量，所以电流为 1 pu：每相有效值 86.6 A，滞后电压 36.9°。
3. 电抗上的电压等于 j1.8 pu 乘以这个电流。加上 $$V$$ = 1 pu，得 $$E$$ = 2.08 + j1.44 pu。
4. 它的模为 2.53 pu，即线电压有效值 1012 V，功角为 34.7°。
5. 这个电动势能承担的最大功率为 1.405 pu，即 84.3 kW，出现在 90°。
6. 验算：1.405 pu 乘以 34.7° 的正弦等于 0.8 pu。

这是由假设数据得到的模型结果，不是测量值。

## 动手试试

```sh
python labs/power-systems/ps_generator.py
python labs/power-systems/ps_generator.py --power 24e3
python labs/power-systems/ps_generator.py --power 24e3 --power-factor 1.0 --no-sweep
```

脚本只需要 Python。它检查功角特性能否还原出计算所用的功率，并检查额定点同时落在三条极限上。

先预测：第二条命令在功率因数不变的情况下把功率减半。电动势也会减半吗？

## 自测

1. G 以功率因数 1 输出 24 kW。求电动势和功角。
2. 在额定电动势下，G 输出 30 kW。求功角和无功功率。
3. 功率不变而励磁改变时，电动势的末端为什么沿一条水平线移动？
4. 有功功率为零时，G 能发出多少无功？这时起限制作用的是哪条极限？
5. G 在额定转速下储存多少动能？一台 500 kVA、惯性常数为 2 s 的电机又储存多少？

<details markdown="1"><summary>答案</summary>

1. $$P$$ = 0.4 pu，$$Q$$ = 0，所以 $$E$$ = 1 + j0.72 pu：1.232 pu，功角 35.8°。
2. $$\sin\delta = 0.5 \times 1.8 / 2.53$$，所以功角为 20.8°。于是 $$Q = (2.53\cos\delta - 1)/1.8$$ = 0.758 pu，即发出 45.5 kvar。
3. 末端的高度是 $$E\sin\delta = x_d P / V$$。功率和端电压不变，它就不会变；变的只是沿参考轴的距离，无功功率随之改变。
4. 在励磁极限上取 $$P$$ = 0：$$(2.53 - 1)/1.8$$ = 0.850 pu，即 51.0 kvar。定子允许 60 kvar，所以起限制作用的是励磁电流。
5. $$1.0\ \mathrm{s} \times 60\ \mathrm{kVA}$$ = 60 kJ，$$2\ \mathrm{s} \times 500\ \mathrm{kVA}$$ = 1000 kJ。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具对同步发电机建模。本课的发电机组属于 `labs/power-systems/network_design.py` 中的课程网络。

## 参考资料

延伸阅读；本课没有转载以下任何内容。

- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[电网中的变压器：联结方式、联结组别与分接头](/academy/power-systems/three-phase-transformer-connections-zh/)。下一课：[潮流问题与节点导纳矩阵](/academy/power-systems/power-flow-problem-and-bus-admittance-zh/)。

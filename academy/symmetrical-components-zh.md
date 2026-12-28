---
academic_references:
- mit-6-061-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/network-analysis/symmetrical-components.zh-CN.md
concept: symmetrical-components
covers: []
domain: power-systems
en_url: /academy/power-systems/symmetrical-components/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_sequence.py
labs:
- labs/power-systems/ps_sequence.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.faults
next_links:
- title: 不对称故障：单相接地、两相短路与两相接地
  url: /academy/power-systems/unbalanced-faults-zh/
permalink: /academy/power-systems/symmetrical-components-zh/
prerequisite_links:
- title: 电网中的变压器：联结方式、联结组别与分接头
  url: /academy/power-systems/three-phase-transformer-connections-zh/
- title: 交流电路用到的复数
  url: /academy/foundations/complex-numbers-for-ac-circuits-zh/
render_with_liquid: false
source_path: curriculum/power-systems/network-analysis/symmetrical-components.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 1c821fb418a0777f3e996847b045b35554f0d0c9a395e2d8d49e5003702ee430
title: 对称分量法：把一组不对称量分解为三组对称量
track: network-analysis
translation_status: machine-translation
translations:
  en: /academy/power-systems/symmetrical-components/
  zh: /academy/power-systems/symmetrical-components-zh/
zh_url: /academy/power-systems/symmetrical-components-zh/
---

<p class="academy-lesson-position">第 2 课（共 3 课）· 故障分析与对称分量</p>

只有三相的情况完全相同时，星形等效的一相才能代表整个电网。接在一相上的负载，或者发生在一相上的故障，都会打破这个前提。本课给出把单相电路找回来的方法：用三个单相电路代替一个。

## 学完能做什么

- 把三个不对称相量分解为正序、负序和零序三组，再把它们合成回去。
- 解释对称电网为什么可以分成三个互相独立的序网络，并画出课程网络的序网络。
- 说出变压器的联结方式和接地如何决定零序网络，并计算一组电压或电流的不平衡度。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps08-decomposition.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps08-decomposition.zh-CN.svg" alt="四幅相量图：一个箭头表示只有 a 相有电流，旁边是正序组、负序组和零序组，每组三个箭头，长度都是它的三分之一" loading="lazy"></picture></figure>

*图 1　只有 a 相有电流的一组量，以及合起来等于它的三组对称量。*

同一频率的任意三个相量，都可以写成三组量之和，每一组都有自己的对称方式。

正序组的三个相量大小相等，按 a、b、c 的顺序依次相差 120°，与正常运行时一样。负序组的顺序是 a、c、b。零序组的三个相量大小相等、方向相同。

这幅图取自[电网中的变压器：联结方式、联结组别与分接头](/academy/power-systems/three-phase-transformer-connections-zh/)里的一个思想实验：把课程网络负载的 64.2 A（舍入前为 64.15 A；额定电压下的有效值）全部放在 a 相上。它的三组分量在每一相都是 21.4 A。

课程网络的参数是有代表性的假设值：它不代表任何实际场站，由它算出的是模型结果，不是测量值。

## 分解与合成

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps08-sum.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps08-sum.zh-CN.svg" alt="三条首尾相接的箭头链：a 相的三个箭头排成一条直线，合起来是全部电流；b 相和 c 相的三个箭头各围成一个闭合的三角形" loading="lazy"></picture></figure>

*图 2　每一相的三个序电流首尾相接地相加。*

所用的工具是算子 $$a = 1\angle 120°$$，一个把相量转过 120° 的复数（见[交流电路用到的复数](/academy/foundations/complex-numbers-for-ac-circuits-zh/)）。于是 $$a^2 = 1\angle 240°$$，并且 $$1 + a + a^2 = 0$$。

设 $$I_a$$、$$I_b$$、$$I_c$$ 是三个线电流的相量，单位 A。a 相的零序、正序和负序分量 $$I_0$$、$$I_1$$ 和 $$I_2$$（单位 A）为

$$
I_0 = \frac{I_a + I_b + I_c}{3}
$$

$$
I_1 = \frac{I_a + a I_b + a^2 I_c}{3}
$$

$$
I_2 = \frac{I_a + a^2 I_b + a I_c}{3}
$$

b 相和 c 相的分量就是 a 相的分量转过相应的角度，所以合成的公式是

$$
I_a = I_0 + I_1 + I_2
$$

$$
I_b = I_0 + a^2 I_1 + a I_2
$$

$$
I_c = I_0 + a I_1 + a^2 I_2
$$

电压的处理方法相同。三个电流之和是 $$3 I_0$$：这就是中性线中的电流。

## 对称电网为什么能分成三个

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps08-return.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps08-return.zh-CN.svg" alt="一个电路：三根导线各有阻抗 Z，流过相同的电流，在右端接在一起；一根阻抗为 Zn 的回路导线把三倍的电流引回来" loading="lazy"></picture></figure>

*图 3　三根相同的导线加一条公共回路，流过零序电流。*

三相的结构完全相同的电网称为对称电网。这时某一序的电流只引起同一序的电压，所以每一序都有自己的单相电路，其中电压 $$V$$ 的单位是 V，阻抗 $$Z$$ 的单位是 Ω：

$$
V_1 = Z_1 I_1
$$

$$
V_2 = Z_2 I_2
$$

$$
V_0 = Z_0 I_0
$$

三个阻抗不一定相等。正序和负序电流相加为零，不需要回路。零序电流则要一起经中性线或大地流回来，回路的阻抗为 $$Z_n$$：

$$
Z_0 = Z + 3 Z_n
$$

线路、电缆和变压器不旋转，对它们有 $$Z_2 = Z_1$$。旋转电机则不同：负序电流产生的磁场逆着转子旋转，电机对它呈现的是另一个电抗。

## 课程网络的序网络

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps08-networks.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps08-networks.zh-CN.svg" alt="从参考母线到母线 3 的三个电路：正序网络有电源、电网、T1 和电缆 A；负序网络没有电源；零序网络中电网被隔开，T1 直接接到参考点" loading="lazy"></picture></figure>

*图 4　从母线 3 看过去的课程网络的正序、负序和零序网络。*

正序网络就是[标幺制下的电网](/academy/power-systems/per-unit-network-and-single-line-diagram-zh/)里的阻抗图：从电源到母线 3 为 0.09 + j0.0637 pu。电源只产生正序电压，所以负序网络的阻抗相同，但没有电源。

零序网络取决于联结方式。T1 的星形中性点接地，给零序电流提供了回路；三角形绕组让与之平衡的电流在其中环流，所以 T1 直接接到参考点。零序电流流不出三角形，网络到这里为止，电网不在其中。

课程设计假设 T1 的零序阻抗等于正序阻抗，电缆的零序阻抗是正序阻抗的 4 倍：在母线 3 处为 0.33 + j0.1187 pu。中性点不接地时，这个网络就断开；中性点经阻抗 $$Z_n$$ 接地时，网络中多出 $$3 Z_n$$。

## 一组量有多不对称

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps08-unbalance&quot;,&quot;id&quot;:&quot;phase-a-current&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;a 相电流与另外两相之比&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps08-unbalance.f01&quot;,&quot;value&quot;:&quot;0 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 0 ×：线电流 0.0 / 64.2 / 64.2 A，正序 42.8 A，负序和零序各 21.4 A，不平衡度 50.0 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;42.8 A&quot;],[&quot;负序&quot;,&quot;21.4 A&quot;],[&quot;不平衡度&quot;,&quot;50.0 %&quot;]]},{&quot;frame&quot;:&quot;ps08-unbalance.f02&quot;,&quot;value&quot;:&quot;0.25 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 0.25 ×：线电流 16.0 / 64.2 / 64.2 A，正序 48.1 A，负序和零序各 16.0 A，不平衡度 33.3 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;48.1 A&quot;],[&quot;负序&quot;,&quot;16.0 A&quot;],[&quot;不平衡度&quot;,&quot;33.3 %&quot;]]},{&quot;frame&quot;:&quot;ps08-unbalance&quot;,&quot;value&quot;:&quot;0.5 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 0.5 ×：线电流 32.1 / 64.2 / 64.2 A，正序 53.5 A，负序和零序各 10.7 A，不平衡度 20.0 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;53.5 A&quot;],[&quot;负序&quot;,&quot;10.7 A&quot;],[&quot;不平衡度&quot;,&quot;20.0 %&quot;]]},{&quot;frame&quot;:&quot;ps08-unbalance.f04&quot;,&quot;value&quot;:&quot;0.75 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 0.75 ×：线电流 48.1 / 64.2 / 64.2 A，正序 58.8 A，负序和零序各 5.3 A，不平衡度 9.1 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;58.8 A&quot;],[&quot;负序&quot;,&quot;5.3 A&quot;],[&quot;不平衡度&quot;,&quot;9.1 %&quot;]]},{&quot;frame&quot;:&quot;ps08-unbalance.f05&quot;,&quot;value&quot;:&quot;1 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 1 ×：线电流 64.2 / 64.2 / 64.2 A，正序 64.2 A，负序和零序各 0.0 A，不平衡度 0.0 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;64.2 A&quot;],[&quot;负序&quot;,&quot;0.0 A&quot;],[&quot;不平衡度&quot;,&quot;0.0 %&quot;]]},{&quot;frame&quot;:&quot;ps08-unbalance.f06&quot;,&quot;value&quot;:&quot;1.25 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 1.25 ×：线电流 80.2 / 64.2 / 64.2 A，正序 69.5 A，负序和零序各 5.3 A，不平衡度 7.7 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;69.5 A&quot;],[&quot;负序&quot;,&quot;5.3 A&quot;],[&quot;不平衡度&quot;,&quot;7.7 %&quot;]]},{&quot;frame&quot;:&quot;ps08-unbalance.f07&quot;,&quot;value&quot;:&quot;1.5 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 1.5 ×：线电流 96.2 / 64.2 / 64.2 A，正序 74.8 A，负序和零序各 10.7 A，不平衡度 14.3 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;74.8 A&quot;],[&quot;负序&quot;,&quot;10.7 A&quot;],[&quot;不平衡度&quot;,&quot;14.3 %&quot;]]},{&quot;frame&quot;:&quot;ps08-unbalance.f08&quot;,&quot;value&quot;:&quot;1.75 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 1.75 ×：线电流 112.3 / 64.2 / 64.2 A，正序 80.2 A，负序和零序各 16.0 A，不平衡度 20.0 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;80.2 A&quot;],[&quot;负序&quot;,&quot;16.0 A&quot;],[&quot;不平衡度&quot;,&quot;20.0 %&quot;]]},{&quot;frame&quot;:&quot;ps08-unbalance.f09&quot;,&quot;value&quot;:&quot;2 ×&quot;,&quot;alt&quot;:&quot;a 相电流为 b 相和 c 相的 2 ×：线电流 128.3 / 64.2 / 64.2 A，正序 85.5 A，负序和零序各 21.4 A，不平衡度 25.0 %。&quot;,&quot;readouts&quot;:[[&quot;正序&quot;,&quot;85.5 A&quot;],[&quot;负序&quot;,&quot;21.4 A&quot;],[&quot;不平衡度&quot;,&quot;25.0 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/network-analysis/ps08-unbalance.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/network-analysis/ps08-unbalance.zh-CN.svg" alt="a 相电流为另外两相的 0.5 倍时的四幅相量图：三个线电流、较大的正序组，以及与 a 相反向的较小的负序组和零序组" loading="lazy"></picture></figure>

*图 5　三个线电流和它们的各序分量。在 AIPE 网站上可以改变 a 相的电流。*

常用的不平衡度 $$u$$ 是负序分量的模与正序分量的模之比，用百分数表示：

$$
u = \frac{\lvert I_2 \rvert}{\lvert I_1 \rvert}
$$

图中 b 相和 c 相为 64.2 A，a 相为它的 0.5 倍：正序 53.5 A，负序 10.7 A，不平衡度为 20.0 %。a 相断开时为 50.0 %。

电压的这个比值对电机很重要：很小的负序电压就会使电机发热。因此并网导则限制一个接入点可以造成的电压不平衡度。

## 算例

把负载的 64.2 A（额定电压下的有效值）全部放在 a 相上；全部数值都是假设值。

1. 这一组量：$$I_a$$ = 64.2 A，沿参考方向；$$I_b = I_c = 0$$。
2. 零序：三者之和除以 3，得 21.4 A。
3. 由于 $$I_b = I_c = 0$$，算子没有可转的量：正序和负序也都是 21.4 A，并且都与 $$I_a$$ 同相。
4. 合成回去：a 相为 3 × 21.4 A = 64.2 A。b 相为 21.4 A 乘以 $$1 + a^2 + a$$，等于零；c 相也是如此。
5. 不平衡度：负序比正序，100.0 %。中性线中的电流为 $$3 I_0$$ = 64.2 A。
6. 在 T1 的另一侧，零序分量留在三角形绕组里。从 400 V 侧到 11 kV 侧，Dyn11 把正序分量向后转 30°，把负序分量向前转 30°（见[电网中的变压器](/academy/power-systems/three-phase-transformer-connections-zh/)）。所以其余两个分量按 400 V / 11 kV 折算后各为 0.778 A，在两条 11 kV 线路中合成 1.35 A，在第三条线路中相互抵消。
7. 从母线 3 看，正序和负序阻抗为 0.09 + j0.0637 pu，模为 0.110 pu。零序网络止于 T1 的三角形绕组：0.33 + j0.1187 pu，即 0.351 pu。

这是由假设数据得到的模型结果，不是测量值。

## 动手试试

```sh
python labs/power-systems/ps_sequence.py
python labs/power-systems/ps_sequence.py --magnitudes 64.2 64.2 0
python labs/power-systems/ps_sequence.py --magnitudes 230 230 207 --unit V --no-sweep
```

脚本只需要 Python，并与 `labs/power-systems/network_design.py` 中的课程设计对照检查。

先预测：第二条命令让 a 相和 b 相带负载，c 相断开。与负载只接在 a 相时相比，不平衡度是更大还是更小？

## 自测

1. 三个 10 A 的电流彼此同相。它们的各序分量是多少？
2. a 相和 b 相各有 64.2 A，相位与对称时相同，c 相断开。求三个序分量的模和不平衡度。
3. 三个相电压为 230 V、230 V 和 207 V，相位与对称时相同。它们的不平衡度是多少？
4. 从母线 3 看过去的零序网络里为什么没有电网？
5. 电缆 B 为 0.04 + j0.01 pu。求从母线 4 看过去的零序阻抗。

<details markdown="1"><summary>答案</summary>

1. $$I_0$$ = 10 A。$$I_1$$ 和 $$I_2$$ 都含有因子 $$1 + a + a^2$$，等于零：这一组量是纯零序。
2. $$I_1 = (I_a + a I_b)/3$$，其中 $$I_b = a^2 I_a$$，且 $$a^3 = 1$$：是 64.2 A 的三分之二，即 42.8 A。$$I_2 = (1 + a) I_a / 3$$ 和 $$I_0 = (1 + a^2) I_a / 3$$ 的模都是 21.4 A。不平衡度为 50.0 %，比只有一相带负载时小。
3. $$V_1$$ 是平均值 222.3 V。$$V_2$$ $${} = (230 + 230 a + 207 a^2)/3$$ $${} = -23 a^2/3$$，模为 7.7 V。不平衡度为 3.4 %。
4. 零序电流需要回路。T1 的三角形绕组在 11 kV 侧只有三个端子，没有回路，所以零序电流进不了电网。从 400 V 侧看，三角形绕组让电流在其中环流，这就把 T1 接到了参考点。
5. T1 取它的正序值，加上电缆 B 的 4 倍：0.01 + j0.0387 加 0.16 + j0.04，得 0.17 + j0.0787 pu，模为 0.187 pu。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具计算对称分量。课程网络关于零序的假设与它的其他数值一起写在 `labs/power-systems/network_design.py` 中。[不对称故障：单相接地、两相短路与两相接地](/academy/power-systems/unbalanced-faults-zh/)把本课的三个序网络在故障点连接起来。

## 参考资料

延伸阅读；本课没有转载以下任何内容。

- MIT 6.061 — Introduction to Electric Power Systems (Spring 2011), https://ocw.mit.edu/courses/6-061-introduction-to-electric-power-systems-spring-2011/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[三相短路与短路容量](/academy/power-systems/symmetrical-fault-currents-zh/)。下一课：[不对称故障：单相接地、两相短路与两相接地](/academy/power-systems/unbalanced-faults-zh/)。

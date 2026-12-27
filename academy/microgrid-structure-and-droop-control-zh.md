---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-systems/modern-grids/microgrid-structure-and-droop-control.zh-CN.md
concept: microgrid-structure-and-droop-control
covers: []
domain: power-systems
en_url: /academy/power-systems/microgrid-structure-and-droop-control/
estimated_time: 55
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-systems/ps_microgrid.py
labs:
- labs/power-systems/ps_microgrid.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: ps.microgrids
next_links: []
permalink: /academy/power-systems/microgrid-structure-and-droop-control-zh/
prerequisite_links:
- title: 构网型变换器：下垂与虚拟惯量
  url: /academy/power-systems/grid-forming-converters-zh/
- title: 牛顿-拉夫逊潮流：电压、潮流与损耗
  url: /academy/power-systems/newton-raphson-power-flow-zh/
render_with_liquid: false
source_path: curriculum/power-systems/modern-grids/microgrid-structure-and-droop-control.zh-CN.md
source_revision: 722444960635c33e489f3824bd6e8e583f67ecc6
source_sha256: a4fb6a7a2380b37103e53ccb25559a5ddf356efa3a7f27d0762b1e0a8a4406f4
title: 微电网：孤岛运行、功率分担与重新并网
track: modern-grids
translation_status: machine-translation
translations:
  en: /academy/power-systems/microgrid-structure-and-droop-control/
  zh: /academy/power-systems/microgrid-structure-and-droop-control-zh/
zh_url: /academy/power-systems/microgrid-structure-and-droop-control-zh/
---

<p class="academy-lesson-position">第 1 课（共 1 课）· 微电网</p>

失去电网时，自己有电源的网络可以单独运行下去。本课让课程网络转入孤岛，由两个电源分担负载，再把它重新并入电网。

## 学完能做什么

- 描述交流、直流和混合微电网，以及其中的角色：构网、馈电、储能、用电
- 计算发电机组与变换器如何按频率下垂分担有功功率，并说出在电阻性的低压电网中无功分担为什么不好
- 讲清转入孤岛和重新并网的过程，并说出二次控制恢复什么

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps20-island.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps20-island.zh-CN.svg" alt="一幅自上而下的单线图：电网和母线 1 位于一台标为“断开”的断路器上方，下面是变压器，然后是母线 2，上面接着发电机组、通向母线 3 和负载的电缆 A，以及通向母线 4 和变换器的电缆 B；每个电源旁边写着它的功率" loading="lazy"></picture></figure>

*图 1　作为孤岛运行的课程网络：孤岛潮流算出的各电源出力。*

母线 1 处的断路器断开，电网已经失去。母线 2 的发电机组和母线 4 的变换器给母线 3 的负载供电，负载为 40 kW，功率因数 0.9。全部参数都是有代表性的假设值，每个结果都是模型结果，不是测量值。

能这样运行的网络就是微电网：电源、储能和负载接在同一个并网点之后，既能并网运行，也能作为孤岛运行。

## 三种类型和四种角色

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps20-kinds.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps20-kinds.zh-CN.svg" alt="混合微电网的单线图：电网经过一台断路器接到交流母线；交流母线上挂着标为“构网”的发电机组和标为“用电”的负载；一台变换器把它与直流母线连接起来，直流母线上有标为“馈电”的光伏、标为“储能”的蓄电池和第二个负载" loading="lazy"></picture></figure>

*图 2　混合微电网：一条交流母线和一条直流母线由变换器连接，图中标出四种角色。*

交流微电网只有交流母线，图 1 的孤岛就是这样。直流微电网有一条直流母线，母线上的电源按电压下垂分担负载，[直流网络：从直流母线到高压直流输电](/academy/power-systems/hvdc-and-dc-distribution-zh/)一课讲过。混合微电网用变换器把两者连接起来。

必须有设备构网：作为电压源保持电压和频率。发电机组能做到，采用[构网型变换器：下垂与虚拟惯量](/academy/power-systems/grid-forming-converters-zh/)一课的控制的变换器也能做到。其他电源只馈电：[跟网型变换器](/academy/power-systems/grid-following-converter-and-pll-zh/)向别人保持的电压注入电流。

储能吸收或放出功率；负载用电。在图 1 的模型里，构网的是发电机组；变换器按自己的下垂分担有功功率，而构网型变换器还会保持一个电压。

## 按频率下垂分担

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;ps20-droop&quot;,&quot;id&quot;:&quot;converter-droop&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;变换器的下垂&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;ps20-droop.f01&quot;,&quot;value&quot;:&quot;1 %&quot;,&quot;alt&quot;:&quot;变换器下垂 1 %：变换器输出 19.02 kW，发电机组输出 22.83 kW；孤岛运行在 49.05 Hz。下垂特性要求变换器输出的功率超过了它的额定值。&quot;,&quot;readouts&quot;:[[&quot;变换器&quot;,&quot;19.02 kW&quot;],[&quot;发电机组&quot;,&quot;22.83 kW&quot;],[&quot;孤岛频率&quot;,&quot;49.05 Hz&quot;]]},{&quot;frame&quot;:&quot;ps20-droop.f02&quot;,&quot;value&quot;:&quot;2 %&quot;,&quot;alt&quot;:&quot;变换器下垂 2 %：变换器输出 12.28 kW，发电机组输出 29.48 kW；孤岛运行在 48.77 Hz。下垂特性要求变换器输出的功率超过了它的额定值。&quot;,&quot;readouts&quot;:[[&quot;变换器&quot;,&quot;12.28 kW&quot;],[&quot;发电机组&quot;,&quot;29.48 kW&quot;],[&quot;孤岛频率&quot;,&quot;48.77 Hz&quot;]]},{&quot;frame&quot;:&quot;ps20-droop.f03&quot;,&quot;value&quot;:&quot;3 %&quot;,&quot;alt&quot;:&quot;变换器下垂 3 %：变换器输出 9.07 kW，发电机组输出 32.66 kW；孤岛运行在 48.64 Hz。&quot;,&quot;readouts&quot;:[[&quot;变换器&quot;,&quot;9.07 kW&quot;],[&quot;发电机组&quot;,&quot;32.66 kW&quot;],[&quot;孤岛频率&quot;,&quot;48.64 Hz&quot;]]},{&quot;frame&quot;:&quot;ps20-droop&quot;,&quot;value&quot;:&quot;4 %&quot;,&quot;alt&quot;:&quot;变换器下垂 4 %：变换器输出 7.19 kW，发电机组输出 34.53 kW；孤岛运行在 48.56 Hz。&quot;,&quot;readouts&quot;:[[&quot;变换器&quot;,&quot;7.19 kW&quot;],[&quot;发电机组&quot;,&quot;34.53 kW&quot;],[&quot;孤岛频率&quot;,&quot;48.56 Hz&quot;]]},{&quot;frame&quot;:&quot;ps20-droop.f05&quot;,&quot;value&quot;:&quot;5 %&quot;,&quot;alt&quot;:&quot;变换器下垂 5 %：变换器输出 5.96 kW，发电机组输出 35.76 kW；孤岛运行在 48.51 Hz。&quot;,&quot;readouts&quot;:[[&quot;变换器&quot;,&quot;5.96 kW&quot;],[&quot;发电机组&quot;,&quot;35.76 kW&quot;],[&quot;孤岛频率&quot;,&quot;48.51 Hz&quot;]]},{&quot;frame&quot;:&quot;ps20-droop.f06&quot;,&quot;value&quot;:&quot;6 %&quot;,&quot;alt&quot;:&quot;变换器下垂 6 %：变换器输出 5.09 kW，发电机组输出 36.63 kW；孤岛运行在 48.47 Hz。&quot;,&quot;readouts&quot;:[[&quot;变换器&quot;,&quot;5.09 kW&quot;],[&quot;发电机组&quot;,&quot;36.63 kW&quot;],[&quot;孤岛频率&quot;,&quot;48.47 Hz&quot;]]},{&quot;frame&quot;:&quot;ps20-droop.f07&quot;,&quot;value&quot;:&quot;7 %&quot;,&quot;alt&quot;:&quot;变换器下垂 7 %：变换器输出 4.44 kW，发电机组输出 37.28 kW；孤岛运行在 48.45 Hz。&quot;,&quot;readouts&quot;:[[&quot;变换器&quot;,&quot;4.44 kW&quot;],[&quot;发电机组&quot;,&quot;37.28 kW&quot;],[&quot;孤岛频率&quot;,&quot;48.45 Hz&quot;]]},{&quot;frame&quot;:&quot;ps20-droop.f08&quot;,&quot;value&quot;:&quot;8 %&quot;,&quot;alt&quot;:&quot;变换器下垂 8 %：变换器输出 3.94 kW，发电机组输出 37.78 kW；孤岛运行在 48.43 Hz。&quot;,&quot;readouts&quot;:[[&quot;变换器&quot;,&quot;3.94 kW&quot;],[&quot;发电机组&quot;,&quot;37.78 kW&quot;],[&quot;孤岛频率&quot;,&quot;48.43 Hz&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps20-droop.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps20-droop.zh-CN.svg" alt="两条频率随功率变化的直线，都从空载时的 50 赫兹向下倾斜，发电机组的较平，变换器的较陡；一条水平虚线与两条直线相交，两个交点都作了标记" loading="lazy"></picture></figure>

*图 3　两个电源的下垂线，以及它们相遇的频率。变换器的下垂从 1 % 变到 8 %；课程设计取 4 %。8 % 时它输出 3.94 kW，孤岛运行在 48.43 Hz。两条下垂线在 50 Hz 处出力为零，即额定频率下空载：这不同于潮流各课中发电机组并网以 30 kW 运行的情形；也不同于构网型变换器一课，那里 50 Hz 对应阶跃前孤岛的负载。在 AIPE 网站上可以改变变换器的下垂。*

[频率控制：惯量、下垂与频率恢复](/academy/power-systems/frequency-control-and-droop-zh/)一课给出了带下垂的机组的增益。第 $$i$$ 个电源的额定功率为 $$P_{r,i}$$（单位 W），下垂为 $$R_i$$（标幺值）。本课规定它的下垂线在额定频率 $$f_0$$（50 Hz）处出力为零，于是在频率 $$f$$（单位 Hz）下它输出

$$
P_i = K_i\,(f_0 - f), \qquad K_i = \frac{P_{r,i}}{R_i\,f_0}
$$

孤岛只有一个频率，两个电源的功率之和等于负载 $$P_L$$（单位 W）：

$$
f = f_0 - \frac{P_L}{K_1 + K_2}, \qquad P_i = P_L\,\frac{K_i}{K_1 + K_2}
$$

下垂相等时，电源按额定功率之比分担，这里是 48 比 10。

在[牛顿-拉夫逊潮流](/academy/power-systems/newton-raphson-power-flow-zh/)一课中，电缆损耗由平衡节点在 50 Hz 下提供；孤岛没有平衡节点，使功率平衡的未知量是它的频率。

实验把频率与母线 3、母线 4 的电压一起求解，用以 100 kVA 为基准的标幺值，负载取恒定的有功和无功功率。发电机组把母线 2 保持在 1.000 pu，并提供全部无功功率；变换器以单位功率因数运行。

下垂为 1 % 时，下垂特性要求变换器输出 19.02 kW，超过了额定值：实验不对它限幅，实际的变换器这时会处在限幅状态。

## 这里的无功为什么分担不好

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps20-terms.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps20-terms.zh-CN.svg" alt="两条从原点出发的直线：有功功率引起的母线 4 电压升高，较陡；同样数值的无功功率引起的升高，斜率只有它的四分之一；两条线上都标出变换器注入的功率处的点" loading="lazy"></picture></figure>

*图 4　电缆 B 上有功功率引起的电压升高，以及作为假想情况的同样数值的无功功率引起的电压升高。*

[线路与电缆：电阻、电抗与电压降落](/academy/power-systems/lines-and-cables-zh/)一课给出了电缆两端电压差的规则。电缆的电阻为 $$r$$、电抗为 $$x$$，它输送的有功功率为 $$p$$、无功功率为 $$q$$，都用标幺值：

$$
\lvert V_4 \rvert - \lvert V_2 \rvert \approx r\,p + x\,q
$$

线路呈感性时，电压跟随 $$q$$，电压对无功功率的下垂就像频率下垂分担有功功率那样分担无功。这条电缆的电阻却是电抗的四倍。变换器的 7.19 kW 使母线 4 升高 0.29 %；同样数值的 kvar 只会使它升高 0.07 %。

这里对端电压做下垂，看到的主要是有功潮流；如果变换器对自己滤波电感后面的电压做下垂，它就有一条自己的感性通路，这类设计正是为此才加上它。各母线的电压也不相等，所以每个电源前面的电缆都会改变它分担的份额。课程设计没有电压下垂，实验也没有对它建模。

## 转入孤岛和重新并网

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-systems/modern-grids/ps20-sequence.zh-CN.narrow.svg"><img src="/assets/academy/power-systems/modern-grids/ps20-sequence.zh-CN.svg" alt="一条经过五个编号阶段的频率曲线：先保持在 50 赫兹，断路器断开处下降，保持在较低的数值，再回升到 50 赫兹，断路器在 50 赫兹下合上" loading="lazy"></picture></figure>

*图 5　转入孤岛、恢复频率和重新并网过程中母线 2 的频率；各段的数值是算出来的，时间没有刻度。*

必须检测到失去电网并断开断路器。随后构网的电源保持电压和频率，发电不够时就要切除负载。

这里发电是够的：两个电源的额定功率共 58 kW。如果发电机组停运，变换器的 10 kW 带不动 40 kW：至少要切除 30 kW。保护也随之改变：由变换器供电的故障可能低于[过电流保护：发现故障并按顺序切除](/academy/power-systems/overcurrent-protection-and-coordination-zh/)一课的动作电流。

二次控制较慢，它包括二次调频和电压的恢复：二次调频把两条下垂线一起上移，直到频率回到额定值；电压则通过给定值恢复。课程设计没有给它的增益，所以这里只画图，不仿真。

断路器合上之前，两侧的电压幅值、频率和相角必须一致。如果停留在第 2 阶段的频率，断开的断路器两侧的相角每 0.70 s 就会转过一圈。

## 算例

图 1 的孤岛；全部数值都是假设值。

1. 发电机组额定功率 48 kW，变换器 10 kW，下垂都是 4 %；负载为 40 kW。
2. 下垂增益：50 Hz 的 4 % 是 2 Hz，所以 48 kW 和 10 kW 除以 2 Hz，合计 29 kW/Hz。
3. 只算负载：40 kW 除以 29 kW/Hz，孤岛运行在 48.62 Hz。机组输出 33.1 kW，变换器输出 6.9 kW。
4. 孤岛潮流再计入 1.73 kW 的电缆损耗：频率为 48.56 Hz，机组输出 34.53 kW，变换器输出 7.19 kW。
5. 由这个潮流得到的电压：母线 3 为 0.963 pu，母线 4 为 1.003 pu，都在假设的 5 % 电压允许范围内。
6. 二次调频：两条下垂线都上移 1.44 Hz，孤岛回到 50 Hz，功率不变。

这是由假设数据得到的模型结果，不是测量值。

## 动手试试

```sh
python labs/power-systems/ps_microgrid.py
python labs/power-systems/ps_microgrid.py --converter-droop 0.02 --no-sweep
python labs/power-systems/ps_microgrid.py --load-power 50e3 --no-sweep
```

脚本只需要 Python。

先预测：第二条命令把变换器的下垂减半。孤岛的频率是升高还是降低？哪个电源多带了负载？

## 自测

1. 变换器的下垂是 2 % 而不是 4 %。不计损耗，只分担 40 kW 的负载，并求频率。对照变换器的额定值，这个结果说明什么？
2. 负载是 50 kW 而不是 40 kW，下垂都是 4 %。只分担负载并求频率。发电机组在额定值以内吗？
3. 变换器处在 10 kW 的限幅状态。不计损耗，对 40 kW 的负载，发电机组输出多少？孤岛运行在什么频率？
4. 二次调频把两条下垂线移动同样的量。为什么分担的比例不变？不计损耗、只算负载时需要移动多少？
5. 电缆 A 为 0.08 + j0.02 pu（以设计的 100 kVA 为基准），输送负载的有功功率 0.4 pu 和无功功率 0.194 pu。算出规则中的两项，并把它们的和与潮流结果比较。

<details markdown="1"><summary>答案</summary>

1. 变换器现在是 10 kW 除以 1 Hz，即 10 kW/Hz，增益合计 34 kW/Hz。机组输出 28.24 kW，变换器输出 11.76 kW，频率为 48.82 Hz。这超过了变换器的 10 kW：它会处在限幅状态。
2. 50 kW 除以 29 kW/Hz，频率下降 1.72 Hz，到 48.28 Hz。机组输出 41.38 kW，在它的 48 kW 以内；变换器输出 8.62 kW。
3. 余下的 30 kW 全由机组承担。按它的 24 kW/Hz，频率下降 1.25 Hz，到 48.75 Hz；计入损耗后，实验得到 31.74 kW 和 48.68 Hz。
4. 平移使两条直线一起上移，两个增益都不变，所以在任何频率下功率之比不变。只算负载时需要 40 kW 除以 29 kW/Hz，即 1.38 Hz；计入损耗后为 1.44 Hz。
5. $$r\,p$$ = 3.20 %，$$x\,q$$ = 0.39 %，合计 3.59 %；孤岛潮流给出的电压下降为 3.73 %。几乎全部由有功功率造成。

</details>

## AIPE 中的应用

目前还没有 AIPE 工具计算微电网。`labs/power-systems/network_design.py` 记录本设计。

## 参考资料

本课由它所依据的各课推导而来；没有转载任何外部资料，学习本课也不需要外部资料。

上一课：[直流网络：从直流母线到高压直流输电](/academy/power-systems/hvdc-and-dc-distribution-zh/)。

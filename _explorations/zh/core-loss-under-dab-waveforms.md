---
title: 双有源桥磁通波形下的磁芯损耗
lang: zh
permalink: /zh/frontiers/core-loss-under-dab-waveforms/
translation_key: core-loss-under-dab-waveforms
status: compared-with-open-data
question: 变换器设计工具所用的 Steinmetz 公式和 iGSE，在双有源桥的磁通波形下与实测磁芯损耗相差多少？这个误差会不会改变一台 10 kW 参考变换器的变压器设计？
description: 在双有源桥磁通波形下，把 Steinmetz 和 iGSE 的磁芯损耗与公开测量数据对比，并看误差对一台 10 kW 变压器设计的影响。
domains:
- magnetics
- converters
topics:
- 磁芯损耗
- 双有源桥
- iGSE
- 变压器设计
opened: 2026-12-25
updated: 2026-12-25
featured: false
schema: 2
finding: 对这台 10 kW 参考变压器，工具的磁芯损耗模型在磁芯热态时够用；磁芯冷态时读数偏高 38 %，而且模型没有直流偏磁项。
limits: 每种材料只有一只小磁环：这里没有任何一项是与实际制作的 E 型磁芯变压器的吻合。90 °C 以上没有数据，而已发布的设计在 100 °C。三段斜率的磁通没有覆盖。在设计磁通下，直流偏磁只覆盖到 15 A/m。铜损和温升是工具未经验证的估算。未经人工评审。
ai_disclosure: 由 AI 智能体规划、计算、校核并撰写：一个构建方，一个用自己的代码重新计算主要数字的独立校核方，另有一个重建了结果的规划智能体负责监督。没有人评审过代码、数字或本文。AIPE 没有制作或测量任何东西。
evidence:
- kind: open-data-comparison
  summary: 对每一行实测数据都计算了工具的 iGSE。在设计工作点，其误差中位数在 25 / 50 / 70 / 90 °C 下分别为 +38 % / +21 % / +10 % / -3 %，每个温度有 17 到 18 行留出数据，来自同一只磁环；第三方数据，未经 AIPE 评审。
  date: 2026-12-25
  link: https://github.com/FulongLi/AIPE-Research/blob/9a6c9546a75971d67a5f3fe10da57826f1aa9511/topics/001-core-loss-under-dab-waveforms/results/heldout_verdicts.json
  dataset:
    name: Princeton MagNet 打包的标量磁芯损耗数据库（N87 及另外九种铁氧体）
    source: GitHub 上的 PrincetonUniversity/magnet，经 AIPE Magnetics Database 0.5.0 读取
    licence: MIT
- kind: model
  summary: 用实测数据表中的损耗代替 iGSE 重新设计了参考变压器：90 °C 下磁芯和匝数相同，总损耗相差在 3.7 % 以内。这是设计计算，不是制作出来的变压器；已发布设计所在的 100 °C 没有数据。
  date: 2026-12-25
  link: https://github.com/FulongLi/AIPE-Research/blob/9a6c9546a75971d67a5f3fe10da57826f1aa9511/topics/001-core-loss-under-dab-waveforms/results/design_consequence.json
hardware_stage:
- id: H1
  prediction: 空载、磁芯 25 °C 时，绕好的 E 70/33/32 损耗为 33.9 W，与磁环数据一致，而不是工具模型给出的 46.6 W。
  quantity: 磁芯损耗
  operating_point: 100 kHz，0.146 T，50 % 三角波磁通，无直流偏磁，磁芯 25 °C
  predicted:
    value: 33.9
    low: 27.1
    high: 40.7
    unit: W
    dominated_by: 从数据所用的磁环换到 E 型磁芯的差别（形状、批次）；为假设，未经推导
  build: N87 材料的 E 70/33/32 磁芯一副，不开气隙，用细线绕 20 + 10 匝，接在 800 V、100 kHz 的全桥上，串隔直电容。
  measurement: 空载下的双绕组 B-H 回线法：开路绕组电压乘以励磁绕组电流，取周期平均。
  instrument:
    class: 200 MHz 及以上的示波器，配差分电压探头和同轴分流器，并做延时校正
    requirement: 损耗的 5 %；数据与模型相差 37 %，2 ns 的延时偏差约带来 1 % 的误差。
  criterion:
    confirmed: 测量值在 27.1 到 40.7 W 之间。
    refuted: 测量值在 27.1 到 40.7 W 之外。
    inconclusive: 测量不确定度大于 6.8 W，即区间的半宽。
- id: H2
  prediction: 25 °C 时的磁芯损耗是 90 °C 时的 1.87 倍，与磁环数据一致；工具的模型给出 2.66 倍。
  quantity: 25 °C 与 90 °C 下磁芯损耗之比
  operating_point: 100 kHz，0.146 T，50 % 三角波磁通，无直流偏磁，磁芯 25 °C 和 90 °C
  predicted:
    value: 1.87
    low: 1.68
    high: 2.05
    unit: ''
    dominated_by: 大磁芯内部的温度梯度，以及损耗最低点随批次的离散；为假设
  build: N87 材料的 E 70/33/32 磁芯一副，不开气隙，用细线绕 20 + 10 匝，接在 800 V、100 kHz 的全桥上，置于温箱中。
  measurement: 空载下的双绕组 B-H 回线法：开路绕组电压乘以励磁绕组电流，取周期平均，两个温度各测一次。
  instrument:
    class: 200 MHz 及以上的示波器，配差分电压探头和同轴分流器，并做延时校正；温箱
    requirement: 比值的 3 %；探头增益相互抵消；数据与模型相差 42 %；90 °C 下延时偏差小于 2 ns。
  criterion:
    confirmed: 测量值在 1.68 到 2.05 之间。
    refuted: 测量值在 1.68 到 2.05 之外。
    inconclusive: 测量不确定度大于 0.19，即区间的半宽。
- id: H4
  prediction: 铁氧体内 15 A/m 的直流磁场使 25 °C 下的磁芯损耗升到无偏磁时的 1.20 倍；工具的模型没有这一项。
  quantity: 铁氧体内有 15 A/m 直流磁场时与无直流磁场时的磁芯损耗之比
  operating_point: 100 kHz，0.146 T，50 % 三角波磁通，磁芯 25 °C，有和没有 15 A/m 直流磁场
  predicted:
    value: 1.2
    low: 1.13
    high: 1.27
    unit: ''
    dominated_by: 对合后的 E 型磁芯内铁氧体中直流磁场的了解程度（残余气隙）；为假设
  build: N87 材料的 E 70/33/32 磁芯一副，不开气隙，用细线绕 20 + 10 匝，接在 800 V、100 kHz 的全桥上，另加一个经扼流圈供电的直流绕组。
  measurement: 空载下的双绕组 B-H 回线法：开路绕组电压乘以励磁绕组电流，取周期平均，有偏磁和无偏磁各测一次。
  instrument:
    class: 200 MHz 及以上的示波器，配差分电压探头和同轴分流器，并做延时校正；精度 1 % 的直流电源
    requirement: 比值的 3 %，对应预测的 20 % 升高；直流磁场须由实测电感量确定。
  criterion:
    confirmed: 测量值在 1.13 到 1.27 之间。
    refuted: 测量值在 1.13 到 1.27 之外。
    inconclusive: 测量不确定度大于 0.07，即区间的半宽。
hardware_stage_link: https://github.com/FulongLi/AIPE-Research/blob/9a6c9546a75971d67a5f3fe10da57826f1aa9511/topics/001-core-loss-under-dab-waveforms/HARDWARE-STAGE.md
software_stage_complete: true
hub:
  uses:
  - aipe.magnetics-design
  - aipe.magnetics-database
  - aipe.electrical-design
  produces: []
learn:
- title: 磁芯损耗与绕组损耗
  url: /academy/power-electronics/core-loss-and-winding-loss-zh/
  kind: AIPE Academy
- title: 变换器中的变压器：模型与设计
  url: /academy/power-electronics/transformer-design-for-converters-zh/
  kind: AIPE Academy
- title: AIPE Magnetics Database（磁性元件数据库）
  url: /zh/database/magnetics/
  kind: 数据
- title: AIPE Magnetics Design
  url: /zh/hub/tools/magnetics-design/
  kind: 工具
figures:
- efig-core-loss-dab-temperature.html
- efig-core-loss-dab-bias.html
intro: 每个变压器磁芯都会把它传递的一部分功率变成热。这部分磁芯损耗决定了磁芯要做多大、工作时有多热；由于没有人能把每个工作点都测一遍，设计工具用公式来预测它：这里用的是 iGSE，即设计工具采用的损耗模型，它由正弦磁通下的测量数据拟合得到。而双有源桥这种常见的隔离型 DC-DC 变换器，加在磁芯上的是三角波磁通。本工作把这个公式与此类磁通下的公开测量数据作了对比，并考察这个差别是否会改变一台 10 kW 参考设计的变压器。
done_items:
- text: 工具的损耗模型在设计工作点相对 N87 实测数据行的误差：25 °C 时 +38 %，50 °C 时 +21 %，70 °C 时 +10 %，90 °C 时 -3 %。
  check: 校核方用自己的代码、规划智能体也各自重新计算：中位数相同。
- text: 用 90 °C 的实测损耗重新做设计：磁芯和匝数相同，总损耗相差在 3.7 % 以内，热点温升相差 -0.8 K。
  check: 校核方重复运行了工具；热点温升未经独立核对。
- text: 直流偏磁：15 A/m 使设计工作点的实测损耗升到 1.13 到 1.23 倍；模型没有这一项。
  check: 校核方和规划智能体用其他插值方法重新计算了该比值。
- text: 两参数的直流偏磁修正在留出数据上通过（16.7 %，基线 29.2 %），在设计工作点不通过（14.4 %，基线 11.5 %）。
  check: 校核方只对 N87 重新计算了拟合和留出误差。
- text: 复现了工具自带的参数集和已发布的设计；一条命令可以重建所有数字。
  check: 校核方重新拟合了参数集；规划智能体重建了整个流程。
open_software:
- 三段斜率的磁通（漏感分配不均、电压变比偏离 1）：公开数据表中没有这种波形。
- 在已发布的设计温度 100 °C 下的对比：公开数据止于 90 °C。
- 设计磁通幅值下高于 15 A/m 的直流偏磁：数据表在 100 kHz 下没有覆盖到。
- 其余九种材料的直流偏磁修正在这里算出了结果，但校核方没有重新计算。
- 第一条假设仍无定论：设计区间内只有 17 到 18 行数据，而要求是 20 行。
---

## 研究问题

变换器设计工具用 Steinmetz 公式或 iGSE 计算变压器的磁芯损耗，而这些模型的参数是由正弦励磁数据拟合得到的。双有源桥加在磁芯上的磁通是三角波或梯形波。对一台 10 kW、800 V 转 400 V、100 kHz 参考设计的变压器，这个误差有多大？它会不会改变设计？

## 假设

在得到第一个结果之前写下：在无直流偏磁、50 % 三角波磁通下，iGSE 在设计工作点与实测损耗的差别在 20 % 以内；并且这个误差不会改变设计（磁芯和匝数相同，总损耗相差在 10 % 以内）。

## 已有知识

Steinmetz 类模型在非正弦磁通和直流偏磁下有误差，这是已经确立的结论，本页不把它当作自己的发现。设计工具自己也声明：它的 iGSE 使用正弦拟合参数，既不考虑直流偏磁，也不考虑弛豫效应。此前缺少的是：对这个工具、这种材料和这个设计，误差具体有多大。本页没有列出文献，因为没有为本页打开并核对过任何一篇。

## AI 辅助研究

先登记了评价指标、留出数据和判定阈值。对每一行实测数据都计算了工具自带的模型；85 到 120 kHz 频段被留出，只打开一次。用实测数据表中的磁芯损耗重新设计了参考变压器。在留出频段之外拟合了一个直流偏磁修正，并在留出频段之内与重新拟合的基线对比检验。另有一个独立的校核方从原始数据表出发，用另一条路径重新计算了主要数字。

## 初步发现

- 在数据覆盖的最高温度 90 °C 下，设计不变：两种算法都选 E 70/33/32、21 : 10 匝；总损耗在设计温度下相差 +1.1 %，在估算的工作温度下相差 -3.7 %；热点温升相差 -0.8 K。
- 在设计工作点，工具自带 iGSE 的误差中位数在 25 / 50 / 70 / 90 °C 下分别为 +38 % / +21 % / +10 % / -3 %。按事先定下的规则，第一条假设的结论是“无定论”（每个温度 17 到 18 行，要求 20 行）。
- 15 A/m 的直流偏磁使设计工作点的实测损耗升到零偏磁时的 1.13 到 1.23 倍。模型没有这一项。
- 磁通带平顶时（漏感集成在变压器内），iGSE 偏低：平顶占比 0.8 时，误差中位数为 -30 % / -29 % / -20 % / -8 %。
- 两参数的偏磁修正对 N87 通过了留出检验（16.7 %，基线为 29.2 %），但在设计工作点没有帮助（14.4 %，基线为 11.5 %）。

## 局限与未知

测量数据来自每种材料的一只小磁环；参考变压器用的是大尺寸 E 型磁芯。数据止于 90 °C，而已发布的设计在 100 °C。三段斜率的磁通（漏感分配不均、电压变比偏离 1）不在数据之内。实际变换器中直流偏磁有多大，本页没有讨论。铜损和温升是设计工具未经验证的估算。校核方对数据表采用的其他插值方法，结果比这里所用的低约 1 %。

## 人工评审与验证

目前没有。没有人评审过代码、数字或文字，AIPE 也没有制作或测量任何东西。对比所用的是第三方公开测量数据，数据库把这些数据标记为未经评审。

## 开放贡献

硬件阶段列出了五条预测，每条都有数值、区间、方法、仪器要求和判定标准；第一条只需要一副磁芯、一个骨架和一次室温下的空载试验。测量结果以 CSV 文件交回，用一条命令即可完成对比。N87 在 90 到 100 °C 之间的损耗数据，以及三段斜率磁通下的损耗数据，可以补上其中两处空白。

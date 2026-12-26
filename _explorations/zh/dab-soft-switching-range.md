---
title: 10 kW 双有源桥的软开关范围
lang: zh
permalink: /zh/frontiers/dab-soft-switching-range/
translation_key: dab-soft-switching-range
status: simulated
question: 对一台 10 kW、800 V 转 400 V、100 kHz、采用单移相调制的双有源桥：把输出电容电荷和死区时间算进去之后，在功率与端口 2 电压构成的平面上，两个桥各自在哪里失去零电压开通？这与设计工具所用的电流方向条件相差多远？
description: 把输出电荷和死区时间算进去之后，一台 10 kW 双有源桥在哪里失去零电压开通，并与电流方向判据对比。
domains:
- converters
- devices
topics:
- 双有源桥
- 零电压开通
- 死区时间
- 输出电容
opened: 2026-12-25
updated: 2026-12-25
featured: false
schema: 2
finding: 死区时间为 200 ns 时，在 400 V 下，参考设计的 800 V 桥（超前桥）在约 5 kW 以下是硬开关；而工具所用的电流方向判据认为它一直到空载都是软开关。
limits: 结果取决于器件上的有效死区时间，而没有任何来源给出这个值：20 ns 的变化会使 400 V 处的边界移动约 0.7 kW。模型和电路忽略了同样的寄生参数（回路电感、栅极驱动的离散、绕组电容、反向恢复）。电容规律由每个器件的四个数据手册标量拟合得到。损耗只计电容能量。未经人工评审。
ai_disclosure: 由 AI 智能体规划、计算、校核并撰写：一个构建方，一个自己编写电路并重新计算主要数字的独立校核方，另有一个重建了结果的规划智能体负责监督。没有人评审过代码、数字或本文。AIPE 没有制作或测量任何东西。
evidence:
- kind: model
  summary: 用随电压变化的输出电容对死区时间内的过程做时域求解：在 400 V 下，超前的 800 V 桥只在 5.2 kW 以上是软开关（区间 3.3 到 6.5 kW）；八只开关全部软开关的区域占平面的 38 %，而按电流方向判据是 74 %。
  date: 2026-12-25
  link: https://github.com/FulongLi/AIPE-Research/blob/ddd61124f54d70624c5dadfba63031ceb5efdcb4/topics/002-dab-soft-switching-range/results/boundaries.csv
- kind: simulation
  summary: 校核方独立编写的 ngspice 开关电路采用自己的电容规律，在 36 个事先登记的点上给出相同的开通时刻漏极电压：100 % 和 97 % 的点相差在母线电压的 10 % 以内。两者忽略了同样的寄生参数；不是测量。
  date: 2026-12-25
  link: https://github.com/FulongLi/AIPE-Research/blob/ddd61124f54d70624c5dadfba63031ceb5efdcb4/topics/002-dab-soft-switching-range/results/confirmation.json
hardware_stage:
- id: H1
  prediction: 在 400 V、2 kW 时，800 V 桥在约 757 V 下开通，是硬开关，而电流方向判据认为是软开关。
  quantity: 800 V 桥中即将开通的器件在栅极开通时刻的漏源电压
  operating_point: 800 V，400 V，2 kW，100 kHz，单移相，栅极处死区时间 200 ns，室温
  predicted:
    value: 757
    low: 504
    high: 800
    unit: V
    dominated_by: 开关节点的杂散电容（假设为 0 到 100 pF），其次是死区时间
  build: 双有源桥，800 V 转 400 V，变比 2，35 µH，C4MS047120K 和 C3M0025065K，开环单移相。
  measurement: 用同一台示波器测一只下管的漏极电压和栅极电压；在栅极离开关断电平的时刻读取漏极电压。
  instrument:
    class: 200 MHz 及以上的示波器，漏极用 100:1 高压无源探头，栅极用无源探头
    requirement: 通道间延时校正到 1 ns：漏极电压变化可达 15 V/ns，而母线电压的 5 % 是 40 V；探头增益误差在 2 % 以内
  criterion:
    confirmed: 测量值在 504 到 800 V 之间。
    refuted: 测量值在 504 到 800 V 之外。
    inconclusive: 测量不确定度大于 148 V（区间的一半；若母线电压的 5 % 更大则取后者）。
- id: H3
  prediction: 死区时间为 100 ns 时，800 V 桥在 400 V、3 kW 下是软开关；而在 200 ns 时，它在约 635 V 下开通。
  quantity: 800 V 桥中即将开通的器件在栅极开通时刻的漏源电压
  operating_point: 800 V，400 V，3 kW，100 kHz，单移相，栅极处死区时间 100 ns，室温
  predicted:
    value: 0
    low: 0
    high: 40
    unit: V
    dominated_by: 软开关阈值，即母线电压的 5 %；模型自身的区间是 0 到 1 V
  build: 双有源桥，800 V 转 400 V，变比 2，35 µH，C4MS047120K 和 C3M0025065K，开环单移相。
  measurement: 用同一台示波器测一只下管的漏极电压和栅极电压；在栅极离开关断电平的时刻读取漏极电压。
  instrument:
    class: 200 MHz 及以上的示波器，漏极用 100:1 高压无源探头，栅极用无源探头
    requirement: 通道间延时校正到 1 ns，探头增益误差在 2 % 以内；在额定功率下确认 100 ns 不会造成直通
  criterion:
    confirmed: 测量值在 0 到 40 V 之间。
    refuted: 测量值在 0 到 40 V 之外。
    inconclusive: 测量不确定度大于 40 V（区间的一半；若母线电压的 5 % 更大则取后者）。
- id: H8
  prediction: 在 400 V、2 kW 下，把死区时间从 200 ns 缩短到 100 ns，变换器损耗降低 26.6 W，即开通时的电容能量。
  quantity: 死区时间为 200 ns 时的变换器损耗减去 100 ns 时的变换器损耗
  operating_point: 800 V，400 V，2 kW，100 kHz，单移相，栅极处死区时间 200 ns 和 100 ns，散热器温度相同
  predicted:
    value: 26.6
    low: 11.5
    high: 34.1
    unit: W
    dominated_by: 开关节点的杂散电容（假设为 0 到 100 pF），其次是死区时间
  build: 双有源桥，800 V 转 400 V，变比 2，35 µH，C4MS047120K 和 C3M0025065K，开环单移相，死区时间可切换。
  measurement: 测两个端口的直流功率，热稳定后交替切换两种死区时间；取两次损耗之差。
  instrument:
    class: 双端口功率分析仪，精度为读数的 0.05 % 加量程的 0.05 % 或更好
    requirement: 在 2 kW 下损耗不确定度约 3 W（作差后增益和偏移误差抵消之前），对应预测的 26.6 W；电气测量即可
  criterion:
    confirmed: 测量值在 11.5 到 34.1 W 之间。
    refuted: 测量值在 11.5 到 34.1 W 之外。
    inconclusive: 测量不确定度大于 11.3 W，即区间的半宽。
hardware_stage_link: https://github.com/FulongLi/AIPE-Research/blob/ddd61124f54d70624c5dadfba63031ceb5efdcb4/topics/002-dab-soft-switching-range/HARDWARE-STAGE.md
software_stage_complete: true
hub:
  uses:
  - aipe.electrical-design
  - aipe.semiconductor-database
  produces: []
learn:
- title: 双有源桥基础
  url: /academy/power-electronics/dual-active-bridge-fundamentals-zh/
  kind: AIPE Academy
- title: 软开关：零电压开关与零电流开关
  url: /academy/power-electronics/soft-switching-zvs-and-zcs-zh/
  kind: AIPE Academy
- title: 死区、米勒误导通与保护
  url: /academy/power-electronics/dead-time-miller-turn-on-and-protection-zh/
  kind: AIPE Academy
- title: AIPE Electrical Design
  url: /zh/hub/tools/electrical-design/
  kind: 工具
figures:
- efig-dab-soft-switching-boundary.html
- efig-dab-soft-switching-dead-time.html
intro: 晶体管如果在两端还有电压时开通，就会把自身电容里储存的能量烧掉，每个周期一次。软开关（零电压开通）则让电路中的电流先把这个电容放空，这发生在同一桥臂两只晶体管都关断的那段很短的死区时间里。设计工具的判断是：只要这个电流方向正确，就算软开关。本工作还计入了需要转移多少电荷、死区时间有多长，对象是一台 10 kW 双有源桥，即一种有两个晶体管电桥的隔离型直流变换器：软开关区域大约只有上述判据所显示的一半。
done_items:
- text: 在功率与端口 2 电压的平面上按三种判据作图：八只开关全部软开关的区域占平面的 38 %，按电流方向判据是 74 %。
  check: 校核方的独立电路在 36 个点上确认并重新计算；规划智能体重建
- text: 机理：电流在死区时间内反向，电压回落；400 V 处的边界在 200 ns 时为 5.2 kW，在 100 ns 时为 2.2 kW。
  check: 校核方的电路在 100、150、200 和 300 ns 下确认；规划智能体自己的小模型
- text: 设计手段：电感取 50 µH 使 400 V 处的边界降到 3.3 kW；变比只是移动硬开关区域；没有一种取值能覆盖整个平面。
  check: 未经独立核对；规划智能体用同一份代码重建
- text: 由电荷和能量平衡得到的 400 V 下的开通损耗：1 kW 时 19.7 W，2 kW 时 27.2 W，而工具假设为零。
  check: 损耗由校核方重新计算；效率的推算链未经独立核对
- text: 400 V 处边界的不确定区间为 3.3 到 6.5 kW，主要取决于 20 ns 的死区时间偏差。
  check: 未经独立核对
open_software:
- 在同一平面上考察其他调制方式（扩展移相、双重移相、三重移相）：这是下一个课题。
- 反向功率流向，除校核方算过的三个点之外：还没有灵敏度分析和损耗表。
- 被忽略、但电路仿真可以包含的寄生参数：回路电感和共源电感、绕组电容、反向恢复。
- 随电流变化的死区时间，而不是一个固定值。
- 在电路中用厂商的器件模型，取代由四个数据手册数值拟合的电容规律。
---

## 研究问题

设计工具判断双有源桥是否软开关的依据是：开关时刻串联电流的方向是否正确。零电压开通还要求在死区时间内把输出电容上的电荷转移完。对这台 10 kW、800 V 转 400 V、100 kHz 的参考设计（变比 2，35 µH，死区时间 200 ns，SiC 器件），两个桥各自在哪里失去零电压开通？这与上述判据相差多远？

## 假设

在得到第一个结果之前写下：这条判据对超前桥偏乐观；对滞后桥则比较接近；并且无论死区时间、电感或变比取什么值，单移相都无法让八只开关在 350 V 到 450 V 范围内全部保持软开关。

## 已有知识

零电压开通需要考虑电荷，而不只是电流方向，这是教科书上的知识，本页不把它当作自己的发现。设计工具自己也说明，它给出的结果是电流方向这一必要条件。此前缺少的是：针对这个设计，把器件电容和死区时间算进去之后的范围图，以及它与上述判据的差距。本页没有列出文献，因为没有为本页打开并核对过任何一篇。

## AI 辅助研究

先登记了三种判据和阈值：电流方向；电感能量与电容能量的比较；以及在给定移相角的周期稳态下，用随电压变化的电容和死区时间对换流过程做时域求解。电容规律由每个器件的四个数据手册数值拟合得到，因为器件数据库中没有曲线。另有一个独立的校核方从原始输入出发编写了自己的开关电路，并重新计算了主要数字。

## 初步发现

- 在 400 V 下，超前的 800 V 桥只在 5.2 kW 以上是软开关（区间 3.3 到 6.5 kW）。电流方向判据在这里看不到边界；两种能量判据给出 1.9 kW 和 2.5 kW。
- 在 100 W 到 10 kW、350 V 到 450 V 的平面上，八只开关全部软开关的区域占 38 %（区间 30 % 到 48 %），而按电流方向判据是 74 %。
- 边界由死区时间决定：桥臂完成换流后，电流在死区时间内反向，电压在栅极开通之前又回落。死区时间为 100 ns 时，400 V 处的边界是 2.2 kW（软开关区域占 54 %）；300 ns 时是 8.5 kW（20 %）。
- 在 350 V 下，400 V 桥在 5.9 kW 以下是硬开关（电流方向判据：4.5 kW）；在 450 V 下，800 V 桥直到额定功率都不是软开关（电流方向判据：5.4 kW 以上为软开关）。第二条假设按原来的表述不成立。
- 在 400 V 下，开通时损失的电容能量在 1 kW 时为 19.7 W，在 2 kW 时为 27.2 W，约合估算效率的 1.8 和 1.3 个百分点，而工具链假设这部分损耗为零。
- 所考察的参数取值中，没有一种能覆盖整个平面：电感取 50 µH 时为 57 %，最好也只有 60 %。其他调制方式是下一个课题。

## 局限与未知

边界取决于器件上的有效死区时间；栅极驱动和器件会使它偏移，偏移多少，这里没有任何来源给出。模型和两个电路忽略了同样的东西：沟道动态、回路电感和共源电感、栅极驱动的时序离散、集总的 100 pF 之外的变压器和布局电容、反向恢复、温度。电容的形状是拟合出来的规律；偏离标称电压处的电荷属于模型结果。损耗只计电容能量，效率数字是估算。唯一的外部参照是一家出版方对一个类似设计的说法，模型与之相符。

## 人工评审与验证

目前没有。没有人评审过代码、数字或文字，AIPE 也没有制作或测量任何东西。最强的证据是：对同一个理想化的变换器，一个模型和一个独立编写的电路仿真结果一致。

## 开放贡献

硬件阶段列出了十条预测，每条都有数值、区间、方法、仪器要求和判定标准。成本最低而又有决定意义的一条，只需要一台采用这些器件的现成电桥、一台示波器和两只探头：测 400 V、2 kW 下开通时刻的漏极电压。实测的有效死区时间，以及这两种器件实测的电荷—电压曲线，对缩小区间的作用最大。测量结果以 CSV 文件交回，用一条命令即可完成对比。

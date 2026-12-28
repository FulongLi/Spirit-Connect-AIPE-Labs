---
academic_references: []
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/machines-and-drives/drives-and-control/volts-per-hertz-control.zh-CN.md
concept: volts-per-hertz-control
covers: []
domain: machines-and-drives
en_url: /academy/machines-and-drives/volts-per-hertz-control/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/machines-and-drives/md_volts_per_hertz.py
labs:
- labs/machines-and-drives/md_volts_per_hertz.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: md.scalar-control
next_links:
- title: 同步电机：与旋转磁场同步的转子
  url: /academy/machines-and-drives/synchronous-machine-field-and-reluctance-torque-zh/
permalink: /academy/machines-and-drives/volts-per-hertz-control-zh/
prerequisite_links:
- title: 机械特性、起动与两项试验
  url: /academy/machines-and-drives/induction-machine-torque-speed-and-starting-zh/
- title: 机械侧：负载、转动惯量与四象限运行
  url: /academy/machines-and-drives/mechanical-load-and-four-quadrant-operation-zh/
- title: 向同一条直流母线多要一点：三次谐波注入与空间矢量调制
  url: /academy/power-electronics/third-harmonic-injection-and-svm-zh/
render_with_liquid: false
source_path: curriculum/machines-and-drives/drives-and-control/volts-per-hertz-control.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 80284d2a0f4192e6c3af5fd5980f3eede5602ee36d30d99d43f85d5d9c5083e1
title: 恒压频比控制：变速而保持磁通
track: drives-and-control
translation_status: machine-translation
translations:
  en: /academy/machines-and-drives/volts-per-hertz-control/
  zh: /academy/machines-and-drives/volts-per-hertz-control-zh/
zh_url: /academy/machines-and-drives/volts-per-hertz-control-zh/
---

> 模块：`md.scalar-control` · 感应电机标量控制，第 1 课 · 难度：本科 · 建议用时：50 分钟 · 实验：`labs/machines-and-drives/md_volts_per_hertz.py`

感应电机运行在略低于同步转速处，而同步转速由频率决定。这一课求出每个频率应当配多大的电压，并说明一台什么都不测量的驱动器能做到什么、做不到什么。

## 学完能做什么

- 解释电压与频率之比恒定为什么能保持磁通，并画出由此得到的一族机械特性。
- 计算定子电阻所要求的低频电压补偿（下文简称补偿）。
- 说明恒转矩区和额定频率以上电压不再升高、磁通下降的区域，并说出开环控制做不到的事：带负载时保持转速、快速响应。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-family.zh-CN.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-family.zh-CN.svg" alt="六条形状相近的机械特性沿转速轴依次排开，每个频率一条；一条随转速平方上升的负载曲线与每条特性在陡峭段相交，圆点标出各交点" loading="lazy"></picture></figure>

*图 1　课程传动系统的感应电机在六个频率下的机械特性，以及它的风机负载。*

课程传动系统的感应电机：7.5 kW、400 V、50 Hz、四极。它的全部参数都是有代表性的假设值，不对应任何产品。电压都是线电压有效值，电流都是有效值，转矩都是气隙转矩。

[机械特性、起动与两项试验](/academy/machines-and-drives/induction-machine-torque-speed-and-starting-zh/)给出了 50 Hz 下的曲线。逆变器选定频率 $$f$$，曲线就随同步转速移动。

负载是课程传动系统设计中的风机：电机自身的摩擦与通风损耗是一个很小的恒定转矩，再加上随转速平方变化的风机转矩，两者在额定转速时合计为额定转矩的 80 %。传动系统稳定在两条曲线的交点（[机械侧：负载、转动惯量与四象限运行](/academy/machines-and-drives/mechanical-load-and-four-quadrant-operation-zh/)）。

## 磁通就是每赫兹的电压

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-law.zh-CN.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-law.zh-CN.svg" alt="上下两幅随频率变化的图：上图中电压沿直线上升，然后保持水平；下图中，电压上升时磁通保持水平，电压不再上升后磁通下降" loading="lazy"></picture></figure>

*图 2　不加补偿时电压随频率的变化，以及带风机负载时由此得到的磁通。*

气隙磁通 $$\Phi$$ 在等效电路的励磁支路上感应出电压 $$E$$（[感应电机：转差率与等效电路](/academy/machines-and-drives/induction-machine-slip-and-equivalent-circuit-zh/)），而 $$E$$ 与相电压（端电压 $$V$$ 除以 $$\sqrt{3}$$）相差不多：

$$
E \propto f\,\Phi
$$

$$
\Rightarrow\quad \Phi \propto \frac{E}{f}
$$

$$
E \approx \frac{V}{\sqrt{3}}
$$

磁通太大，铁心饱和；磁通太小，白白损失转矩。所以控制把 $$V/f$$ 保持在额定值，400 V / 50 Hz = 8 V/Hz。

高于 50 Hz 时，电压保持在电机的额定值 400 V，尽管课程的逆变器能给出 566 V（[向同一条直流母线多要一点：三次谐波注入与空间矢量调制](/academy/power-electronics/third-harmonic-injection-and-svm-zh/)）。此后磁通按 $$1/f$$ 下降。

## 每个频率一条曲线

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;md10-frequency&quot;,&quot;id&quot;:&quot;frequency&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;频率&quot;,&quot;default&quot;:4,&quot;steps&quot;:[{&quot;frame&quot;:&quot;md10-frequency.f01&quot;,&quot;value&quot;:&quot;5 Hz&quot;,&quot;alt&quot;:&quot;5 Hz、51.5 V 时曲线终止于 150 rpm；风机运行在 149.6 rpm，电流为 8.31 A，磁通为额定磁通的 131.5 %。最大转矩为 65 N m，不加补偿时为 39 N m。实际电机在这样的磁通下已经饱和。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;149.6 rpm&quot;],[&quot;最大转矩&quot;,&quot;65 N m&quot;],[&quot;电流&quot;,&quot;8.31 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f02&quot;,&quot;value&quot;:&quot;10 Hz&quot;,&quot;alt&quot;:&quot;10 Hz、90.0 V 时曲线终止于 300 rpm；风机运行在 298.6 rpm，电流为 7.34 A，磁通为额定磁通的 115.9 %。最大转矩为 90 N m，不加补偿时为 71 N m。实际电机在这样的磁通下已经饱和。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;298.6 rpm&quot;],[&quot;最大转矩&quot;,&quot;90 N m&quot;],[&quot;电流&quot;,&quot;7.34 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f03&quot;,&quot;value&quot;:&quot;15 Hz&quot;,&quot;alt&quot;:&quot;15 Hz、128.7 V 时曲线终止于 450 rpm；风机运行在 447.1 rpm，电流为 7.06 A，磁通为额定磁通的 110.4 %。最大转矩为 108 N m，不加补偿时为 94 N m。实际电机在这样的磁通下已经饱和。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;447.1 rpm&quot;],[&quot;最大转矩&quot;,&quot;108 N m&quot;],[&quot;电流&quot;,&quot;7.06 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f04&quot;,&quot;value&quot;:&quot;20 Hz&quot;,&quot;alt&quot;:&quot;20 Hz、167.4 V 时曲线终止于 600 rpm；风机运行在 594.8 rpm，电流为 7.02 A，磁通为额定磁通的 107.5 %。最大转矩为 121 N m，不加补偿时为 110 N m。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;594.8 rpm&quot;],[&quot;最大转矩&quot;,&quot;121 N m&quot;],[&quot;电流&quot;,&quot;7.02 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency&quot;,&quot;value&quot;:&quot;25 Hz&quot;,&quot;alt&quot;:&quot;25 Hz、206.2 V 时曲线终止于 750 rpm；风机运行在 741.9 rpm，电流为 7.19 A，磁通为额定磁通的 105.7 %。最大转矩为 130 N m，不加补偿时为 123 N m。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;741.9 rpm&quot;],[&quot;最大转矩&quot;,&quot;130 N m&quot;],[&quot;电流&quot;,&quot;7.19 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f06&quot;,&quot;value&quot;:&quot;30 Hz&quot;,&quot;alt&quot;:&quot;30 Hz、244.9 V 时曲线终止于 900 rpm；风机运行在 888.2 rpm，电流为 7.61 A，磁通为额定磁通的 104.4 %。最大转矩为 137 N m，不加补偿时为 132 N m。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;888.2 rpm&quot;],[&quot;最大转矩&quot;,&quot;137 N m&quot;],[&quot;电流&quot;,&quot;7.61 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f07&quot;,&quot;value&quot;:&quot;35 Hz&quot;,&quot;alt&quot;:&quot;35 Hz、283.7 V 时曲线终止于 1050 rpm；风机运行在 1033.8 rpm，电流为 8.29 A，磁通为额定磁通的 103.3 %。最大转矩为 143 N m，不加补偿时为 139 N m。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;1033.8 rpm&quot;],[&quot;最大转矩&quot;,&quot;143 N m&quot;],[&quot;电流&quot;,&quot;8.29 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f08&quot;,&quot;value&quot;:&quot;40 Hz&quot;,&quot;alt&quot;:&quot;40 Hz、322.5 V 时曲线终止于 1200 rpm；风机运行在 1178.7 rpm，电流为 9.27 A，磁通为额定磁通的 102.4 %。最大转矩为 147 N m，不加补偿时为 144 N m。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;1178.7 rpm&quot;],[&quot;最大转矩&quot;,&quot;147 N m&quot;],[&quot;电流&quot;,&quot;9.27 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f09&quot;,&quot;value&quot;:&quot;45 Hz&quot;,&quot;alt&quot;:&quot;45 Hz、361.2 V 时曲线终止于 1350 rpm；风机运行在 1322.8 rpm，电流为 10.55 A，磁通为额定磁通的 101.6 %。最大转矩为 150 N m，不加补偿时为 149 N m。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;1322.8 rpm&quot;],[&quot;最大转矩&quot;,&quot;150 N m&quot;],[&quot;电流&quot;,&quot;10.55 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f10&quot;,&quot;value&quot;:&quot;50 Hz&quot;,&quot;alt&quot;:&quot;50 Hz、400.0 V 时曲线终止于 1500 rpm；风机运行在 1466.2 rpm，电流为 12.13 A，磁通为额定磁通的 100.9 %。最大转矩为 153 N m，不加补偿时为 153 N m。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;1466.2 rpm&quot;],[&quot;最大转矩&quot;,&quot;153 N m&quot;],[&quot;电流&quot;,&quot;12.13 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f11&quot;,&quot;value&quot;:&quot;55 Hz&quot;,&quot;alt&quot;:&quot;55 Hz、400.0 V 时曲线终止于 1650 rpm；风机运行在 1599.8 rpm，电流为 14.77 A，磁通为额定磁通的 90.5 %。最大转矩为 129 N m，不加补偿时为 129 N m。电流高于额定电流 14.29 A。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;1599.8 rpm&quot;],[&quot;最大转矩&quot;,&quot;129 N m&quot;],[&quot;电流&quot;,&quot;14.77 A&quot;]]},{&quot;frame&quot;:&quot;md10-frequency.f12&quot;,&quot;value&quot;:&quot;60 Hz&quot;,&quot;alt&quot;:&quot;60 Hz、400.0 V 时曲线终止于 1800 rpm；风机运行在 1727.1 rpm，电流为 18.37 A，磁通为额定磁通的 81.3 %。最大转矩为 110 N m，不加补偿时为 110 N m。电流高于额定电流 14.29 A。&quot;,&quot;readouts&quot;:[[&quot;带风机时转速&quot;,&quot;1727.1 rpm&quot;],[&quot;最大转矩&quot;,&quot;110 N m&quot;],[&quot;电流&quot;,&quot;18.37 A&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-frequency.zh-CN.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-frequency.zh-CN.svg" alt="几行文字给出频率、电压、转速、最大转矩、电流和磁通，下面是一条终止于转速轴中点的机械特性；一条虚线曲线略低于它，一条负载曲线在它的底部附近与它相交于一个圆点" loading="lazy"></picture></figure>

*图 3　一个频率下的曲线和带风机负载时的工作点，这里是 25 Hz。在 AIPE 网站上可以改变频率。*

磁通保持不变，曲线陡峭段的斜率就不变，只是沿转速轴平移；低频时只有峰值低一些。风机稳定在陡峭段：25 Hz 时转速为 741.9 rpm，略低于同步转速 750 rpm。

## 低频：定子电阻占去一份电压

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-boost.zh-CN.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-boost.zh-CN.svg" alt="上下两幅随频率变化的图：上图中一条线从静止时的十几伏降到额定频率时的零；下图是三条磁通曲线，一条水平，一条在低频下垂，一条在低频上翘" loading="lazy"></picture></figure>

*图 4　补偿增加的电压，以及有补偿和无补偿时的磁通。*

$$E$$ 等于端电压减去 $$R_s$$ 和 $$X_{ls}$$ 上的压降。电抗上的压降和 $$E$$ 一样随频率减小；$$R_s$$ 上的压降却不变。所以低频带负载时磁通下降，最大转矩也随之下降。

补偿就是把缺少的电压加上去。要在额定转矩下保持额定磁通，就把额定相电压中随频率变化的部分按比例缩小，其余部分保留，用额定点的相量表示（下标 N；$$I_N$$ 是定子绕组中的电流）：

$$
V_\varphi(f)
$$

$$
{} = \left\lvert \frac{f}{f_N}\left(V_{\varphi N} - R_s I_N\right) + R_s I_N \right\rvert
$$

增加的相电压可以用 $$R_s I_N \cos\varphi\,(1 - f/f_N)$$ 很好地估算。25 Hz 时公式给出线电压 206.2 V，而不是 200 V。

这个补偿只适合一种负载：带风机时，它在 25 Hz 给出额定磁通的 105.7 %，在 5 Hz 给出 131.5 %，实际电机此时已经饱和。风机只需要很少的补偿，甚至不需要。图 1 和图 3 用的就是这个补偿。

这个补偿到 50 Hz 时减小为零。它不是多数驱动器提供的那种设定，即在每个频率都加上几伏的固定补偿；实验把后者也算出来作比较（`fixed_boost`）。

## 额定频率以上：恒功率

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-regions.zh-CN.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-regions.zh-CN.svg" alt="两条随频率变化的曲线：一条在额定频率以下保持水平，此后缓慢下降；另一条上升到额定频率处的峰值，此后下降得更快；额定频率以上的区域加了底色" loading="lazy"></picture></figure>

*图 5　额定电流下的转矩和最大转矩，从 5 Hz 到 100 Hz。*

50 Hz 以下磁通保持不变，额定电流给出额定转矩：这是恒转矩区。

再往上，额定电流下的转矩大致按 $$1/f$$ 下降，所以轴功率保持在 7.5 kW 附近。最大转矩大致按 $$1/f^2$$ 下降，60 Hz 时为 110 N m。

从 54.2 Hz 起，风机需要的电流就超过额定电流。

## 开环控制做不到的事

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/machines-and-drives/drives-and-control/md10-slip.zh-CN.narrow.svg"><img src="/assets/academy/machines-and-drives/drives-and-control/md10-slip.zh-CN.svg" alt="两条随频率变化的曲线：一条在额定频率以下保持水平，此后上升；另一条从接近零开始，越升越陡，最后越过前一条" loading="lazy"></picture></figure>

*图 6　额定转矩下和带风机负载时，转速比指令低多少。*

没有任何环节测量转速。转速比指令的同步转速低一个转差，而转差由负载决定：有补偿时，额定转矩下为 42.6 rpm，在 50 Hz 以下的每个频率都是如此。

在 25 Hz 时，这相当于指令的 5.7 %。如果此时负载从风机增大到额定转矩，转速下降 34 rpm。

实验只计算稳态。实际电机对频率阶跃的响应缓慢而且带振荡，因为没有任何环节直接控制它的磁通和转矩；所以这类驱动器让频率沿斜坡变化。

## 算例

课程传动系统的感应电机，频率为 25 Hz；所有数值都是假设值。

1. 不加补偿：8 V/Hz × 25 Hz = 200 V。同步转速为 750 rpm。
2. 200 V 时的最大转矩：123 N m；400 V、50 Hz 时为 153 N m。
3. 按额定转矩补偿：公式给出 206.2 V，多出 6.2 V。
4. 206.2 V 时的最大转矩：130 N m。最大转矩点的电流大得多，压降也大得多。
5. 有补偿、带风机负载：741.9 rpm、10.7 N m 和 7.19 A。

这是在假设参数的线性电路上的计算，不是测量值：实际电机会饱和，定子电阻也随温度变化。

## 动手试试

```sh
python labs/machines-and-drives/md_volts_per_hertz.py
python labs/machines-and-drives/md_volts_per_hertz.py --frequency 10
python labs/machines-and-drives/md_volts_per_hertz.py --load-share 0.4
```

脚本只需要 Python。本课的数值在 `at_frequency`、`against_frequency`、`above_rated` 和 `open_loop` 中。

先预测：10 Hz 时，有补偿的最大转矩比 25 Hz 时大还是小？补偿增加的电压是更多还是更少？

## 自测

1. 一台额定 400 V、50 Hz 的四极电机运行在 30 Hz。不加补偿时电压是多少？同步转速是多少？
2. 同一台电机运行在 75 Hz，电压保持 400 V。它的磁通是额定磁通的多少？如果 50 Hz 时最大转矩为 150 N m，此时大约是多少？
3. 一台电机在额定点（50 Hz）定子绕组电流为 12 A，功率因数为 0.8，$$R_s$$ 为 0.5 Ω。估算 10 Hz 时的补偿电压，分别按相电压和线电压给出。
4. 额定转矩下，一套传动系统在每个频率都比指令低 40 rpm。指令为 1500 rpm 和 150 rpm 时，这各占指令的多少？
5. 补偿按额定转矩整定。为什么它对一台在 5 Hz 空转的电机有害？

<details markdown="1"><summary>答案</summary>

1. 400 V / 50 Hz = 8 V/Hz，所以 8 V/Hz × 30 Hz = 240 V。同步转速为 60 × 30 / 2 = 900 rpm。
2. 磁通随 $$V/f$$ 变化：50 / 75 = 额定磁通的 66.7 %。最大转矩大致随它的平方下降：150 N m × 0.444 = 66.7 N m。
3. 与电压同相的压降为 0.5 Ω × 12 A × 0.8 = 4.8 V。10 Hz 时的系数为 1 − 10 / 50 = 0.8：相电压增加 3.84 V，即线电压增加 6.65 V。
4. 40 / 1500 = 2.7 %，40 / 150 = 26.7 %。
5. 补偿对应的是负载电流在 $$R_s$$ 上的压降。空载时没有这个压降，端电压几乎全部加在励磁支路上：磁通高于额定磁通，铁心饱和，电流增大。

</details>

## AIPE 中的应用

恒压频比控制只要求逆变器的调制器得到一个幅值和一个频率。它适合风机和水泵：它们低速时转矩很小，转速也不必十分准确。本课不需要任何 AIPE 工具。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- A. E. Fitzgerald, C. Kingsley, S. D. Umans, *Electric Machinery*, 第 6 版, McGraw-Hill, 2003：转速与转矩控制一章。
- N. Mohan, T. M. Undeland, W. P. Robbins, *Power Electronics: Converters, Applications, and Design*, 第 3 版, Wiley, 2003：感应电动机传动一章。

本课以[机械特性、起动与两项试验](/academy/machines-and-drives/induction-machine-torque-speed-and-starting-zh/)、[机械侧：负载、转动惯量与四象限运行](/academy/machines-and-drives/mechanical-load-and-four-quadrant-operation-zh/)和[向同一条直流母线多要一点：三次谐波注入与空间矢量调制](/academy/power-electronics/third-harmonic-injection-and-svm-zh/)为基础。上一课：[机械特性、起动与两项试验](/academy/machines-and-drives/induction-machine-torque-speed-and-starting-zh/)。下一课：[同步电机：与旋转磁场同步的转子](/academy/machines-and-drives/synchronous-machine-field-and-reluctance-torque-zh/)。

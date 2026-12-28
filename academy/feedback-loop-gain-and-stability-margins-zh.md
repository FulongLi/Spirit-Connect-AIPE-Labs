---
academic_references:
- mit-6-302-2007
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/signals/feedback-loop-gain-and-stability-margins.zh-CN.md
concept: feedback-loop-gain-and-stability-margins
covers: []
domain: foundations
en_url: /academy/foundations/feedback-loop-gain-and-stability-margins/
estimated_time: 60
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/feedback_margins.py
labs:
- labs/foundations/feedback_margins.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: f.signals
next_links:
- title: 开关单元：Buck、Boost 与半桥
  url: /academy/power-electronics/switching-cells-and-steady-state-balance-zh/
permalink: /academy/foundations/feedback-loop-gain-and-stability-margins-zh/
prerequisite_links:
- title: 传递函数与波特图
  url: /academy/foundations/transfer-functions-and-bode-plots-zh/
render_with_liquid: false
source_path: curriculum/foundations/signals/feedback-loop-gain-and-stability-margins.zh-CN.md
source_revision: 1138cef2107fec11c1fd70a790a4bed8ea9b878a
source_sha256: 4977e565a847b3f01b4b21c99c24b68b2f431129e101b2be8175dba7ede2824d
title: 反馈、环路增益与稳定裕度
track: signals-and-control
translation_status: machine-translation
translations:
  en: /academy/foundations/feedback-loop-gain-and-stability-margins/
  zh: /academy/foundations/feedback-loop-gain-and-stability-margins-zh/
zh_url: /academy/foundations/feedback-loop-gain-and-stability-margins-zh/
---

> 模块：`f.signals` · 信号、系统与反馈，第 2 课 · 难度：本科 · 建议用时：60 分钟 · 实验：`labs/foundations/feedback_margins.py`

调节器测量实际得到的量，把它与想要的量比较，再根据差值采取行动。增益足够时，电路因此变得精确；增益太大，或者反应来得太晚，电路就会振荡。

## 学完能做什么

- 求出反馈环路的环路增益，并说明它对误差的作用。
- 在环路增益的波特图上读出穿越频率、相位裕度和增益裕度。
- 根据相位裕度预测闭环对阶跃的响应。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s2-three.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s2-three.zh-CN.svg" alt="同一个环路的三条阶跃响应：一条慢慢爬到参考值，一条很快到达并略有超调，一条远远冲过参考值并来回振荡" loading="lazy"></picture></figure>

*图 1　同一个环路，控制器取三种增益：相位裕度分别为 76°、62° 和 17°。*

## 环路

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s2-loop.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s2-loop.zh-CN.svg" alt="方框图：参考值 r 进入比较点，误差 e 依次经过控制器、延迟和被控对象成为输出 y，一条线把 y 引回比较点" loading="lazy"></picture></figure>

*图 2　本课的环路，即 $$\beta = 1$$ 的情形：输出直接反馈回来。*

参考值 $$r$$ 是想要的量，输出 $$y$$ 是测得的量。增益为 $$A$$ 的前向通道作用在两者之差上，输出的一部分 $$\beta$$ 被反馈回来：$$y = A\,(r - \beta y)$$。绕环路一圈的乘积 $$T = A\beta$$ 就是环路增益；比较点的负号不计入其中。

$$
\frac{y}{r} = \frac{A}{1 + T} = \frac{1}{\beta}\cdot\frac{T}{1 + T}
$$

$$
\frac{e}{r} = \frac{1}{1 + T}
$$

第一个比值是闭环增益，它不是环路增益；$$e = r - \beta y$$ 是误差。本课的环路把输出直接反馈回来，即 $$\beta = 1$$，前向通道由一个积分控制器、一个纯延迟和一个只有一个极点的被控对象组成：

$$
T(s) = \frac{\omega_i}{s}\cdot\frac{\mathrm{e}^{-sT_d}}{1 + s/\omega_p}
$$

其中 $$\omega_i$$ = 20 krad/s（千弧度每秒），$$\omega_p$$ = 100 krad/s，$$T_d$$ = 15 μs，都是取整的假设值，不对应任何产品。延迟代表数字控制中的计算延迟和调制延迟，这是[数字控制：采样、延迟与离散补偿器](/academy/power-electronics/digital-control-sampling-and-delay-zh/)一课的内容。

## 环路增益使误差变小

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s2-error.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s2-error.zh-CN.svg" alt="对数坐标上的一条曲线：环路增益为 1 时误差为 50 %，环路增益为 1000 时降到 0.1 %" loading="lazy"></picture></figure>

*图 3　剩余的误差随恒定环路增益的变化。*

环路增益大的地方，$$T/(1 + T)$$ 几乎等于 1，闭环增益几乎等于 $$1/\beta$$，与 $$A$$ 的细节无关。运算放大器的同相接法是第一个例子。放大器就是 $$A$$，很大而且不准，比如低频时为 100 000（假设值；频率升高时它会下降），两只电阻把输出的 $$\beta$$ = 0.1 反馈回来。

环路增益是 10 000，闭环增益是 9.999，而想要的是 10。放大器增益减半时它仍有 9.998：决定增益的是电阻，不是放大器。

本课环路中的积分器沿着频率轴做着同样的事。除以 $$s$$ 就是积分，它的增益 $$\omega_i/\omega$$ 随频率降低而无限增大，所以对恒定的参考值没有稳态误差。在 50 Hz，环路增益仍有 64，误差约为参考值的 1/64，即 1.6 %。

## 环路为什么会振荡

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s2-return.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s2-return.zh-CN.svg" alt="三条彼此同相的正弦曲线：一条幅值为 1 的虚线，一条只有它四分之一大的小正弦，还有一条与虚线完全重合" loading="lazy"></picture></figure>

*图 4　让一个 10.5 kHz 的正弦绕环路一圈；在这个频率，环路把相位转过 180°。*

积分器在所有频率下都使相位转过 −90°，极点最多再转 −90°。延迟不改变幅值，但它造成的滞后度数与频率成正比。$$T$$ 的相位到达 −180° 的地方，信号回来时已经上下颠倒，比较点又把它翻转一次：本来要起抵消作用的东西，现在变成了叠加。

如果该处的环路增益等于或大于 1，回来的信号至少和送出去的一样大，环路自己就能把它维持下去。对本课这样增益和相位都只降不升的环路，增益因此必须在相位到达 −180° 之前降到 1 以下。

## 读出裕度

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s2-margins.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s2-margins.zh-CN.svg" alt="环路增益及其相位随对数频率的变化：穿越频率处有一段表示相位裕度的线段，相位为 −180 度处有一段表示增益裕度的线段" loading="lazy"></picture></figure>

*图 5　环路增益的波特图和两个裕度。*

两个裕度都从环路增益的波特图上读，决不从闭环的波特图上读。穿越频率是环路增益等于 1（0 dB）的频率。相位裕度表示该处的相位离 −180° 还有多远：

$$
\varphi_m = 180^\circ + \angle T(j\omega_c)
$$

对本课的环路，角频率 $$\omega$$ 处环路增益的模是

$$
\lvert T(j\omega) \rvert = \frac{\omega_i}{\omega\,\sqrt{1 + (\omega/\omega_p)^2}}
$$

其中没有延迟；它的相位（以度为单位）是

$$
\angle T(j\omega) = -90^\circ - \arctan\frac{\omega}{\omega_p}
$$

$$
{} - \omega T_d\cdot\frac{180^\circ}{\pi}
$$

增益裕度在相位为 −180° 的频率处读：它是该处的环路增益低于 0 dB 的分贝数。对本课这样的环路，稳定时两个裕度都是正的。注意单位：$$\omega = 2\pi f$$ 的单位是 rad/s，$$f$$ 的单位是 Hz；分贝值是电压之比取 $$20\log_{10}$$。

## 裕度与阶跃响应

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;s2-step&quot;,&quot;id&quot;:&quot;gain&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;积分增益&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;s2-step.f01&quot;,&quot;value&quot;:&quot;10 krad/s&quot;,&quot;alt&quot;:&quot;积分增益为 10 krad/s 时，环路的穿越频率为 1.58 kHz，相位裕度 75.8°，阶跃响应没有超调。&quot;,&quot;readouts&quot;:[[&quot;穿越频率&quot;,&quot;1.58 kHz&quot;],[&quot;相位裕度&quot;,&quot;75.8°&quot;],[&quot;超调量&quot;,&quot;0.0 %&quot;]]},{&quot;frame&quot;:&quot;s2-step.f02&quot;,&quot;value&quot;:&quot;15 krad/s&quot;,&quot;alt&quot;:&quot;积分增益为 15 krad/s 时，环路的穿越频率为 2.36 kHz，相位裕度 68.8°，阶跃响应的超调量为 0.1 %。&quot;,&quot;readouts&quot;:[[&quot;穿越频率&quot;,&quot;2.36 kHz&quot;],[&quot;相位裕度&quot;,&quot;68.8°&quot;],[&quot;超调量&quot;,&quot;0.1 %&quot;]]},{&quot;frame&quot;:&quot;s2-step&quot;,&quot;value&quot;:&quot;20 krad/s&quot;,&quot;alt&quot;:&quot;积分增益为 20 krad/s 时，环路的穿越频率为 3.12 kHz，相位裕度 62.0°，阶跃响应的超调量为 4.3 %。&quot;,&quot;readouts&quot;:[[&quot;穿越频率&quot;,&quot;3.12 kHz&quot;],[&quot;相位裕度&quot;,&quot;62.0°&quot;],[&quot;超调量&quot;,&quot;4.3 %&quot;]]},{&quot;frame&quot;:&quot;s2-step.f04&quot;,&quot;value&quot;:&quot;30 krad/s&quot;,&quot;alt&quot;:&quot;积分增益为 30 krad/s 时，环路的穿越频率为 4.59 kHz，相位裕度 49.1°，阶跃响应的超调量为 20.2 %。&quot;,&quot;readouts&quot;:[[&quot;穿越频率&quot;,&quot;4.59 kHz&quot;],[&quot;相位裕度&quot;,&quot;49.1°&quot;],[&quot;超调量&quot;,&quot;20.2 %&quot;]]},{&quot;frame&quot;:&quot;s2-step.f05&quot;,&quot;value&quot;:&quot;40 krad/s&quot;,&quot;alt&quot;:&quot;积分增益为 40 krad/s 时，环路的穿越频率为 5.96 kHz，相位裕度 37.3°，阶跃响应的超调量为 37.7 %。&quot;,&quot;readouts&quot;:[[&quot;穿越频率&quot;,&quot;5.96 kHz&quot;],[&quot;相位裕度&quot;,&quot;37.3°&quot;],[&quot;超调量&quot;,&quot;37.7 %&quot;]]},{&quot;frame&quot;:&quot;s2-step.f06&quot;,&quot;value&quot;:&quot;50 krad/s&quot;,&quot;alt&quot;:&quot;积分增益为 50 krad/s 时，环路的穿越频率为 7.24 kHz，相位裕度 26.4°，阶跃响应的超调量为 55.0 %。&quot;,&quot;readouts&quot;:[[&quot;穿越频率&quot;,&quot;7.24 kHz&quot;],[&quot;相位裕度&quot;,&quot;26.4°&quot;],[&quot;超调量&quot;,&quot;55.0 %&quot;]]},{&quot;frame&quot;:&quot;s2-step.f07&quot;,&quot;value&quot;:&quot;60 krad/s&quot;,&quot;alt&quot;:&quot;积分增益为 60 krad/s 时，环路的穿越频率为 8.44 kHz，相位裕度 16.5°，阶跃响应的超调量为 71.9 %。&quot;,&quot;readouts&quot;:[[&quot;穿越频率&quot;,&quot;8.44 kHz&quot;],[&quot;相位裕度&quot;,&quot;16.5°&quot;],[&quot;超调量&quot;,&quot;71.9 %&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s2-step.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s2-step.zh-CN.svg" alt="一条阶跃响应：很快到达参考值，并超过它百分之几，最高点处有一个圆点" loading="lazy"></picture></figure>

*图 6　闭环的阶跃响应；控制器的增益在 AIPE 网站上可调。*

增大 $$\omega_i$$ 会把整条环路增益曲线抬高，穿越频率右移，而那里的相位更低：环路变快了，相位裕度变小了，阶跃响应出现超调。相位裕度在 60° 附近时，输出只超过参考值百分之几；低于约 45° 时输出来回振荡，到 0° 时永远停不下来。所以通常的设计目标是 45° 到 60° 的相位裕度和约 10 dB 的增益裕度。

## 算例

上面的环路：$$\omega_i$$ = 20 krad/s，$$\omega_p$$ = 100 krad/s，$$T_d$$ = 15 μs。

1. 穿越频率：$$\lvert T \rvert$$ 在 $$\omega_c$$ = 19.6 krad/s 处等于 1，比 $$\omega_i$$ 略低，因为极点远在其上。这就是 3.12 kHz。
2. 该处的相位：积分器贡献 −90°，极点贡献 −11.1°，延迟贡献 −16.9°。
3. 相位裕度：180° 减去这三项，得 62.0°。
4. 相位在 10.5 kHz 到达 −180°。该处的环路增益为 −11.9 dB，所以增益裕度为 11.9 dB。
5. 阶跃响应：输出超过参考值 4.3 %。
6. 延迟为 30 μs 时，穿越频率不变，因为延迟不改变幅值；相位裕度降到 45.2°。

实验脚本用数值搜索求出穿越频率，并对闭环做时域步进计算。以上是对线性模型的计算，不是测量值。

## 动手试试

```sh
python labs/foundations/feedback_margins.py
python labs/foundations/feedback_margins.py --delay 30e-6
python labs/foundations/feedback_margins.py --integrator-gain 60e3
python labs/foundations/feedback_margins.py --pole 50e3
```

裕度在 `loop` 一段，图 6 各步的数值在 `against_gain` 一段。

先预测，再运行最后一条命令：极点从 100 krad/s 改到 50 krad/s，相位裕度是增大还是减小？

## 自测

1. 某个频率下环路增益为 200。该频率的参考值有多大比例成为剩余的误差？
2. 增益为 50 000 的放大器把输出的 0.01 反馈回来。环路增益和闭环增益各是多少？
3. 环路增益穿过 0 dB 时相位为 −135°。相位裕度是多少？
4. 在相位为 −180° 的频率处，环路增益为 0.2。增益裕度是多少？增益还可以增大到多少倍？
5. 环路的穿越频率为 2 kHz。额外增加 50 μs 的延迟会损失多少相位裕度？

<details markdown="1"><summary>答案</summary>

1. $$1/(1 + T)$$ = 1/201 = 0.50 %。
2. 环路增益为 $$T = A\beta$$ = 50 000 × 0.01 = 500。闭环增益为 $$A/(1 + T)$$ = 50 000/501 = 99.80，比反馈所要求的 100 略低。
3. 180° − 135° = 45°。
4. $$20\log_{10}(1/0.2)$$ = 14.0 dB。增益增大到 5 倍时环路才会振荡。
5. 延迟使相位转过 $$360^\circ \cdot f\,T_d$$ = 360° × 2 kHz × 50 μs = 36°。

</details>

## AIPE 中的应用

[dq 坐标系与电流环](/academy/power-electronics/dq-frame-and-current-loop-zh/)围绕逆变器的电感闭合了这样一个环路：它的控制器使环路增益成为 $$\omega_c/s$$，限制带宽（大致就是穿越频率）的是延迟，而不是电感。

有两课以本课为基础：[平均法与 Buck 变换器的小信号模型](/academy/power-electronics/averaging-and-the-buck-small-signal-model-zh/)给出被控对象，[电压模式控制与补偿器设计](/academy/power-electronics/voltage-mode-control-and-compensator-design-zh/)为它设计控制器。本课不需要任何 AIPE 工具。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- G. F. Franklin, J. D. Powell, A. Emami-Naeini, *Feedback Control of Dynamic Systems*, 第 8 版, Pearson, 2019：频率响应设计法一章。
- K. J. Åström, R. M. Murray, *Feedback Systems: An Introduction for Scientists and Engineers*, 第 2 版, Princeton University Press, 2021：频域分析与频域设计各章。
- R. W. Erickson, D. Maksimović, *Fundamentals of Power Electronics*, 第 3 版, Springer, 2020：控制器设计一章。
- MIT 6.302 — Feedback Systems (Spring 2007), https://ocw.mit.edu/courses/6-302-feedback-systems-spring-2007/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[传递函数与波特图](/academy/foundations/transfer-functions-and-bode-plots-zh/)。下一课：[开关单元：Buck、Boost 与半桥](/academy/power-electronics/switching-cells-and-steady-state-balance-zh/)。

---
academic_references:
- mit-6-003-2011
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/foundations/signals/transfer-functions-and-bode-plots.zh-CN.md
concept: transfer-functions-and-bode-plots
covers: []
domain: foundations
en_url: /academy/foundations/transfer-functions-and-bode-plots/
estimated_time: 60
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/foundations/transfer_functions.py
labs:
- labs/foundations/transfer_functions.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: f.signals
next_links:
- title: 反馈、环路增益与稳定裕度
  url: /academy/foundations/feedback-loop-gain-and-stability-margins-zh/
permalink: /academy/foundations/transfer-functions-and-bode-plots-zh/
prerequisite_links:
- title: 相量、阻抗与交流功率
  url: /academy/foundations/phasors-impedance-and-ac-power-zh/
- title: RLC 电路与谐振
  url: /academy/foundations/rlc-circuits-and-resonance-zh/
render_with_liquid: false
source_path: curriculum/foundations/signals/transfer-functions-and-bode-plots.zh-CN.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 15764bca958b4657de0220c8520d60b836f7a74c808fb00cf8e1f4bb82e30811
title: 传递函数与波特图
track: signals-and-control
translation_status: machine-translation
translations:
  en: /academy/foundations/transfer-functions-and-bode-plots/
  zh: /academy/foundations/transfer-functions-and-bode-plots-zh/
zh_url: /academy/foundations/transfer-functions-and-bode-plots-zh/
---

> 模块：`f.signals` · 信号、系统与反馈，第 1 课 · 难度：本科 · 建议用时：60 分钟 · 实验：`labs/foundations/transfer_functions.py`

把一个正弦信号送进由电阻、电容和电感组成的电路，出来的仍是同频率的正弦。传递函数一次说清每个频率下它变小了多少、晚了多少。

## 学完能做什么

- 用变量 $$s$$ 写出简单电路的传递函数，并找出它的极点和零点。
- 根据转折频率、斜率和品质因数，画出以分贝表示的增益和以度表示的相位随频率变化的草图。
- 说明 LC 滤波器让某个给定频率通过多少。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-sine.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-sine.zh-CN.svg" alt="两个周期内两条同频率的正弦曲线：输入峰值为 1 V，输出幅值较小并向右平移" loading="lazy"></picture></figure>

*图 1　4.8 Ω 和 100 μF 组成的 RC 低通，频率 332 Hz。输入 1 V 时输出为 0.71 V，并滞后 45°。*

## 从 jω 到 s

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-pole.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-pole.zh-CN.svg" alt="左：平面的负实轴上有两个叉号。右：两条衰减的指数曲线，衰减较快的一条对应更靠左的叉号" loading="lazy"></picture></figure>

*图 2　两种电阻下 RC 低通的极点，以及它所代表的衰减过程。*

相量一课给出电容的阻抗 $$1/(j\omega C)$$，其中 $$\omega = 2\pi f$$ 是角频率，单位 rad/s。把 $$j\omega$$ 记作 $$s$$。RC 低通是一个分压器，输出与输入之比就是它的传递函数：

$$
H(s) = \frac{1/(sC)}{R + 1/(sC)} = \frac{1}{1 + sRC}
$$

电容的规律 $$i = C\,\mathrm{d}v/\mathrm{d}t$$ 对任何波形都成立，而求导变成了乘以 $$s$$：$$H(s)$$ 就是用代数形式写出的电路微分方程。对正弦信号，令 $$s = j\omega$$，$$H$$ 的模就是幅值之比，它的角度（辐角）就是相移，和相量法的结果一样。

一般地，$$s$$ 可以是任意复数，它所代表的信号是 $$e^{st}$$：$$s = j\omega$$ 在虚轴上时是稳态正弦，$$s$$ 在负实轴上时是衰减的指数。使分母为零的 $$s$$ 值叫极点。这里它在 $$s = -1/(RC)$$，而暂态一课中的阶跃响应正是按 $$e^{-t/RC}$$ 衰减：极点就是电路自身暂态的衰减速率。

## 分贝与对数坐标

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-decibels.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-decibels.zh-CN.svg" alt="同一条增益曲线画了两次：在线性坐标上它贴着两条坐标轴，在对数坐标上用分贝表示时先平后沿直线下降" loading="lazy"></picture></figure>

*图 3　同一个 RC 低通的增益，画了两次。*

增益和频率都跨越许多个数量级，线性坐标会把它们挤到一个角落里。所以频率轴取对数坐标，相等的比值占相等的长度；频率相差十倍叫一个十倍频程。增益用分贝表示：

$$
G_{\mathrm{dB}} = 20\,\log_{10}\lvert H \rvert
$$

系数 20 用于电压之比或电流之比。有几个值值得记住：比值 10 是 20 dB，100 是 40 dB，2 是 6.0 dB，$$1/\sqrt{2}$$ 是 −3.0 dB。增益相乘，分贝相加；小于 1 的增益用分贝表示是负数。

## 一个极点的波特图

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;s1-corner&quot;,&quot;id&quot;:&quot;resistance&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;电阻&quot;,&quot;default&quot;:2,&quot;steps&quot;:[{&quot;frame&quot;:&quot;s1-corner.f01&quot;,&quot;value&quot;:&quot;1.2 Ω&quot;,&quot;alt&quot;:&quot;电阻为 1.2 Ω 时，时间常数为 0.12 ms，转折频率在 1326 Hz：低于它增益是平的，高于它每十倍频程下降 20 dB；该处相位为 −45°。&quot;,&quot;readouts&quot;:[[&quot;时间常数&quot;,&quot;0.12 ms&quot;],[&quot;转折频率&quot;,&quot;1326 Hz&quot;]]},{&quot;frame&quot;:&quot;s1-corner.f02&quot;,&quot;value&quot;:&quot;2.4 Ω&quot;,&quot;alt&quot;:&quot;电阻为 2.4 Ω 时，时间常数为 0.24 ms，转折频率在 663 Hz：低于它增益是平的，高于它每十倍频程下降 20 dB；该处相位为 −45°。&quot;,&quot;readouts&quot;:[[&quot;时间常数&quot;,&quot;0.24 ms&quot;],[&quot;转折频率&quot;,&quot;663 Hz&quot;]]},{&quot;frame&quot;:&quot;s1-corner&quot;,&quot;value&quot;:&quot;4.8 Ω&quot;,&quot;alt&quot;:&quot;电阻为 4.8 Ω 时，时间常数为 0.48 ms，转折频率在 332 Hz：低于它增益是平的，高于它每十倍频程下降 20 dB；该处相位为 −45°。&quot;,&quot;readouts&quot;:[[&quot;时间常数&quot;,&quot;0.48 ms&quot;],[&quot;转折频率&quot;,&quot;332 Hz&quot;]]},{&quot;frame&quot;:&quot;s1-corner.f04&quot;,&quot;value&quot;:&quot;9.6 Ω&quot;,&quot;alt&quot;:&quot;电阻为 9.6 Ω 时，时间常数为 0.96 ms，转折频率在 166 Hz：低于它增益是平的，高于它每十倍频程下降 20 dB；该处相位为 −45°。&quot;,&quot;readouts&quot;:[[&quot;时间常数&quot;,&quot;0.96 ms&quot;],[&quot;转折频率&quot;,&quot;166 Hz&quot;]]},{&quot;frame&quot;:&quot;s1-corner.f05&quot;,&quot;value&quot;:&quot;19.2 Ω&quot;,&quot;alt&quot;:&quot;电阻为 19.2 Ω 时，时间常数为 1.92 ms，转折频率在 83 Hz：低于它增益是平的，高于它每十倍频程下降 20 dB；该处相位为 −45°。&quot;,&quot;readouts&quot;:[[&quot;时间常数&quot;,&quot;1.92 ms&quot;],[&quot;转折频率&quot;,&quot;83 Hz&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-corner.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-corner.zh-CN.svg" alt="RC 低通的增益和相位随对数频率的变化，各带一组虚线表示的直线渐近线，转折频率处有一个圆点" loading="lazy"></picture></figure>

*图 4　RC 低通的增益和相位；电阻在 AIPE 网站上可调。*

这样画出的增益和相位随频率变化的图叫波特图。$$\omega RC$$ 很小时，$$1/(1 + j\omega RC)$$ 的模接近 1；这个乘积很大时，模接近 $$1/(\omega RC)$$：先平，然后每十倍频程下降 20 dB。两条直线相交于转折频率

$$
f_c = \frac{1}{2\pi RC}
$$

这里是 332 Hz。在转折频率处，精确曲线比直线低 3.0 dB，这是两者相差最大的地方。相位从 0° 变到 −90°，在转折频率处为 −45°；从 $$f_c/10$$ 到 $$10 f_c$$ 画一条直线，它与精确相位的差别不超过 5.7°。

## 两个极点

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;s1-damping&quot;,&quot;id&quot;:&quot;load&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;负载电阻&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;s1-damping.f01&quot;,&quot;value&quot;:&quot;0.6 Ω&quot;,&quot;alt&quot;:&quot;负载为 0.6 Ω 时，品质因数为 0.49：滤波器阻尼很大，增益没有尖峰，始终不超过 0 dB；谐振频率处为 −6.2 dB。&quot;,&quot;readouts&quot;:[[&quot;品质因数&quot;,&quot;0.49&quot;],[&quot;谐振频率处增益&quot;,&quot;−6.2 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping.f02&quot;,&quot;value&quot;:&quot;1.2 Ω&quot;,&quot;alt&quot;:&quot;负载为 1.2 Ω 时，品质因数为 0.98：谐振频率处的增益为 −0.2 dB，接近尖峰的顶点，之后每十倍频程下降 40 dB。&quot;,&quot;readouts&quot;:[[&quot;品质因数&quot;,&quot;0.98&quot;],[&quot;谐振频率处增益&quot;,&quot;−0.2 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping.f03&quot;,&quot;value&quot;:&quot;2.4 Ω&quot;,&quot;alt&quot;:&quot;负载为 2.4 Ω 时，品质因数为 1.96：谐振频率处的增益为 5.8 dB，接近尖峰的顶点，之后每十倍频程下降 40 dB。&quot;,&quot;readouts&quot;:[[&quot;品质因数&quot;,&quot;1.96&quot;],[&quot;谐振频率处增益&quot;,&quot;5.8 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping&quot;,&quot;value&quot;:&quot;4.8 Ω&quot;,&quot;alt&quot;:&quot;负载为 4.8 Ω 时，品质因数为 3.92：谐振频率处的增益为 11.9 dB，接近尖峰的顶点，之后每十倍频程下降 40 dB。&quot;,&quot;readouts&quot;:[[&quot;品质因数&quot;,&quot;3.92&quot;],[&quot;谐振频率处增益&quot;,&quot;11.9 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping.f05&quot;,&quot;value&quot;:&quot;9.6 Ω&quot;,&quot;alt&quot;:&quot;负载为 9.6 Ω 时，品质因数为 7.84：谐振频率处的增益为 17.9 dB，接近尖峰的顶点，之后每十倍频程下降 40 dB。&quot;,&quot;readouts&quot;:[[&quot;品质因数&quot;,&quot;7.84&quot;],[&quot;谐振频率处增益&quot;,&quot;17.9 dB&quot;]]},{&quot;frame&quot;:&quot;s1-damping.f06&quot;,&quot;value&quot;:&quot;19.2 Ω&quot;,&quot;alt&quot;:&quot;负载为 19.2 Ω 时，品质因数为 15.68：谐振频率处的增益为 23.9 dB，接近尖峰的顶点，之后每十倍频程下降 40 dB。&quot;,&quot;readouts&quot;:[[&quot;品质因数&quot;,&quot;15.68&quot;],[&quot;谐振频率处增益&quot;,&quot;23.9 dB&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-damping.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-damping.zh-CN.svg" alt="带负载 LC 滤波器的增益和相位：在 1.3 kHz 附近有一个尖峰，谐振频率处有一个圆点，然后沿虚线直线下降；相位从 0 度转到 −180 度" loading="lazy"></picture></figure>

*图 5　小型变换器的输出滤波器，150 μH 和 100 μF，负载 4.8 Ω；负载在 AIPE 网站上可调。*

小型变换器的输出滤波器仍是一个分压器，上面是 $$sL$$，下面是电容与负载 $$R$$ 的并联：

$$
H(s) = \frac{1}{1 + s\,\dfrac{L}{R} + s^2 LC}
$$

分母在两个 $$s$$ 值处为零：两个极点。频率远高于它们时，$$s^2$$ 项起主导作用，所以增益每十倍频程下降 40 dB，相位最终趋于 −180°。两者之间是 [RLC 电路与谐振](/academy/foundations/rlc-circuits-and-resonance-zh/)一课讲的谐振，那一课的固有频率 $$f_0$$ 在这里叫谐振频率，连同品质因数：

$$
f_0 = \frac{1}{2\pi\sqrt{LC}}, \qquad Q = R\,\sqrt{\frac{C}{L}}
$$

在 $$f_0$$ 处增益恰好等于 $$Q$$。曲线的最高点比 $$f_0$$ 略低、比 $$Q$$ 略高；$$Q$$ 小于 $$1/\sqrt{2}$$ 时根本没有尖峰。负载轻意味着阻尼小、尖峰高。

## 零点的作用与极点相反

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/foundations/signals-and-feedback/s1-zero.zh-CN.narrow.svg"><img src="/assets/academy/foundations/signals-and-feedback/s1-zero.zh-CN.svg" alt="LC 滤波器的增益和相位，分别对应理想电容和带串联电阻的电容：约 80 kHz 以上，第二条增益曲线下降的陡度减半，相位回升到 −90 度" loading="lazy"></picture></figure>

*图 6　同一个滤波器：电容为理想电容，以及电容串联 20 mΩ（假设值，不对应任何产品）。*

实际的电容带有一个很小的串联电阻 $$r$$，即等效串联电阻。它的阻抗变成 $$r + 1/(sC)$$，$$H(s)$$ 的分子多出一个因子 $$1 + s\,rC$$，分母则几乎不变。使分子为零的 $$s$$ 值叫零点，它的转折频率是

$$
f_z = \frac{1}{2\pi rC}
$$

高于这个频率，该因子每十倍频程上升 20 dB，并使相位最多增加 90°：它抵消了两个极点中的一个。传递函数是这类因子的乘积，所以它们的分贝相加、度数相加；每经过一个转折频率，斜率就改变 20 dB/十倍频程。

## 算例

小型变换器的输出滤波器：150 μH、100 μF，负载 4.8 Ω。它的输入是 24 V、100 kHz 的矩形波，占空比 0.5。

1. 谐振频率：$$f_0 = 1/(2\pi\sqrt{LC})$$ = 1.30 kHz。
2. 品质因数：$$Q = R\sqrt{C/L}$$ = 3.92。这就是 $$f_0$$ 处的增益，即 11.9 dB。
3. 矩形波中含有一个开关频率的正弦，即它的基波。高电平为 $$V$$、占空比为 $$D$$ 时，基波峰值为 $$(2V/\pi)\sin(\pi D)$$ = 15.28 V。
4. 在 100 kHz，滤波器的增益为 −75.4 dB。基波在输出端还剩峰值 2.58 mV。
5. 电容串联 20 mΩ 时，零点在 79.6 kHz。100 kHz 处的增益升到 −71.4 dB，剩下峰值 4.13 mV。

实验脚本对同样的电路做时域步进计算，得到相同的幅值和相位。以上是对理想元件的计算，不是测量值。

## 动手试试

```sh
python labs/foundations/transfer_functions.py
python labs/foundations/transfer_functions.py --resistance 9.6
python labs/foundations/transfer_functions.py --esr 0.05
```

本课的数值在 `one_pole`、`two_poles`、`zero` 和 `switching` 各段；与时域步进计算的对比在 `time_domain` 一段。

先预测，再用第二条命令检验：负载电阻增大一倍时，谐振频率、品质因数和 100 kHz 处的增益各有什么变化？

## 自测

1. 增益为 0.05。用分贝表示是多少？
2. RC 低通的电阻为 1 kΩ，电容为 10 nF。转折频率在哪里？在十倍于该频率处，增益和相位各是多少？
3. 滤波器的电感为 10 μH，电容为 47 μF，负载 1 Ω。谐振频率和品质因数各是多少？
4. 按渐近线读，这个滤波器对 500 kHz 的衰减是多少？
5. 电容的串联电阻为什么会使 LC 滤波器在高频下变差？

<details markdown="1"><summary>答案</summary>

1. $$20\log_{10} 0.05$$ = −26.0 dB。
2. $$f_c = 1/(2\pi RC)$$ = 15.9 kHz。在 159 kHz 处，按渐近线增益为 −20 dB，相位接近 −90°（精确值为 −84.3°）。
3. $$f_0 = 1/(2\pi\sqrt{LC})$$ = 7.34 kHz，$$Q = R\sqrt{C/L}$$ = 2.17。
4. 高于 $$f_0$$ 时增益每十倍频程下降 40 dB：$$-40\log_{10}(500/7.34)$$ = −73.3 dB。
5. 高于零点时，电容支路的阻抗只剩它的串联电阻，不再随频率下降。这时只有电感还在起作用，所以增益每十倍频程只下降 20 dB 而不是 40，更多的开关频率成分会通过。

</details>

## AIPE 中的应用

下一课在同样的图上读出环路的稳定性。[dq 坐标系与电流环](/academy/power-electronics/dq-frame-and-current-loop-zh/)把逆变器的电感写成只有一个极点的传递函数 $$1/(R + sL)$$，并让控制器的零点正好落在这个极点上。

有两课以本课为基础：[平均法与 Buck 变换器的小信号模型](/academy/power-electronics/averaging-and-the-buck-small-signal-model-zh/)和[电压模式控制与补偿器设计](/academy/power-electronics/voltage-mode-control-and-compensator-design-zh/)。本课不需要任何 AIPE 工具。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- A. V. Oppenheim, A. S. Willsky, S. H. Nawab, *Signals and Systems*, 第 2 版, Prentice Hall, 1997：拉普拉斯变换和频率响应各章。
- A. Agarwal, J. H. Lang, *Foundations of Analog and Digital Electronic Circuits*, Morgan Kaufmann, 2005：正弦稳态、阻抗与频率响应以及谐振各章。
- R. W. Erickson, D. Maksimović, *Fundamentals of Power Electronics*, 第 3 版, Springer, 2020：变换器传递函数一章。
- MIT 6.003 — Signals and Systems (Fall 2011), https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[向量、矩阵与状态空间](/academy/foundations/vectors-matrices-and-state-space-zh/)。下一课：[反馈、环路增益与稳定裕度](/academy/foundations/feedback-loop-gain-and-stability-margins-zh/)。

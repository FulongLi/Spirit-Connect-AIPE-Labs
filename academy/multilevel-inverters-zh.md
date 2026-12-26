---
academic_references:
- mit-6-622-2023
academy_page: true
canonical_source_url: https://github.com/FulongLi/AIPE-Academy/blob/main/curriculum/power-electronics/ac-dc-and-dc-ac/multilevel-inverters.zh-CN.md
concept: multilevel-inverters
covers: []
domain: power-electronics
en_url: /academy/power-electronics/multilevel-inverters/
estimated_time: 50
lab_urls:
- https://github.com/FulongLi/AIPE-Academy/blob/main/labs/power-electronics/multilevel_inverter.py
labs:
- labs/power-electronics/multilevel_inverter.py
lang: zh
layout: academy
lesson_format: aipe-lesson-v3
lesson_status: draft
lesson_type: lesson
level: undergraduate
math: true
module: pe.inverters
next_links:
- title: 导通损耗与开关损耗的估算
  url: /academy/power-electronics/conduction-and-switching-loss-estimation-zh/
permalink: /academy/power-electronics/multilevel-inverters-zh/
prerequisite_links:
- title: 向同一条直流母线多要一点：三次谐波注入与空间矢量调制
  url: /academy/power-electronics/third-harmonic-injection-and-svm-zh/
- title: 输出滤波器：L、LC 与 LCL
  url: /academy/power-electronics/output-filters-l-lc-lcl-zh/
render_with_liquid: false
source_path: curriculum/power-electronics/ac-dc-and-dc-ac/multilevel-inverters.zh-CN.md
source_revision: 45ca1305ec66f18f6447c28272db4ed5fc50dc19
source_sha256: 95611f190d537b1ebccb5a50a182fbce1027a4c41fecf98b9e914f07546d7b28
title: 多电平逆变器：中点钳位、飞跨电容与级联 H 桥
track: ac-dc-and-dc-ac
translation_status: machine-translation
translations:
  en: /academy/power-electronics/multilevel-inverters/
  zh: /academy/power-electronics/multilevel-inverters-zh/
zh_url: /academy/power-electronics/multilevel-inverters-zh/
---

> 模块：`pe.inverters` · 逆变器与滤波器，第 3 课 · 难度：本科 · 建议用时：50 分钟 · 实验：`labs/power-electronics/multilevel_inverter.py`

两电平桥臂只能在直流母线的两条母线之间二选一。在中间给它加上第三个电平，它每走一步的台阶就矮一半。

## 学完能做什么

- 说出第三个输出电平对开关的阻断电压和输出谐波的影响。
- 说出构成多电平桥臂的三种方式，以及每种方式需要什么。
- 解释什么必须保持平衡，以及为什么。

## 核心图

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/n2-leg.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/n2-leg.zh-CN.svg" alt="一个电路：四只开关串联组成的桥臂跨接在由两只电容构成的直流母线上，两只二极管从母线中点分别接到外侧开关与内侧开关之间" loading="lazy"></picture></figure>

*图 1　中点钳位式三电平桥臂。*

直流母线由两只电容分成两半；它们的中点也叫中性点。上面两只开关导通时，输出接到母线顶端；下面两只导通时，接到底端；中间两只导通时，经一只二极管接到中点。于是每只开关只需阻断母线电压的一半。

接在母线 $$V_{dc}$$ 上的 $$N$$ 电平桥臂，要求开关阻断

$$
V_{block} = \frac{V_{dc}}{N-1}
$$

## 台阶更多，台阶更矮

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/n2-waveform.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/n2-waveform.zh-CN.svg" alt="一个周期内的两幅图：两电平逆变桥的线电压，脉冲在零和整个母线电压之间；三电平逆变桥的线电压，是五个电平的阶梯，脉冲只有一半高" loading="lazy"></picture></figure>

*图 2　两电平和三电平逆变桥的线电压。*

两个 $$N$$ 电平桥臂之间的线电压有 $$2N-1$$ 个电平。三电平逆变桥只在相邻电平之间切换，线电压沿着阶梯跟随正弦。台阶矮一半，每一个电压沿加在电机或电缆绝缘上的电压也小一半。

## 谐波更小

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/n2-spectra.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/n2-spectra.zh-CN.svg" alt="同一刻度下的两幅线谱：两电平逆变桥的谱线很高，三电平逆变桥的矮得多，两者都成组地位于开关频率的各整数倍处" loading="lazy"></picture></figure>

*图 3　母线电压和载波频率相同时相电压的谐波。*

台阶小，谐波就小。谐波还在原来的位置，即开关频率的各整数倍附近，但[上一课](/academy/power-electronics/output-filters-l-lc-lcl-zh/)的滤波器要做的事少了。同一只电感里的纹波更小；或者说，更小的电感就能得到同样的纹波。

## 要看调制比

<figure class="afig academy-figure" data-interactive="{&quot;version&quot;:&quot;1.0&quot;,&quot;figure&quot;:&quot;n2-modulation&quot;,&quot;id&quot;:&quot;modulation&quot;,&quot;kind&quot;:&quot;range&quot;,&quot;label&quot;:&quot;调制比&quot;,&quot;default&quot;:3,&quot;steps&quot;:[{&quot;frame&quot;:&quot;n2-modulation.f01&quot;,&quot;value&quot;:&quot;0.20&quot;,&quot;alt&quot;:&quot;调制比 0.20：线电压的加权畸变率，两电平为 0.386 %，三电平为 0.414 %；三电平的线电压用到 3 个电平。&quot;,&quot;readouts&quot;:[[&quot;畸变率，两电平&quot;,&quot;0.386 %&quot;],[&quot;畸变率，三电平&quot;,&quot;0.414 %&quot;],[&quot;线电压电平数&quot;,&quot;3&quot;]]},{&quot;frame&quot;:&quot;n2-modulation.f02&quot;,&quot;value&quot;:&quot;0.40&quot;,&quot;alt&quot;:&quot;调制比 0.40：线电压的加权畸变率，两电平为 0.329 %，三电平为 0.270 %；三电平的线电压用到 3 个电平。&quot;,&quot;readouts&quot;:[[&quot;畸变率，两电平&quot;,&quot;0.329 %&quot;],[&quot;畸变率，三电平&quot;,&quot;0.270 %&quot;],[&quot;线电压电平数&quot;,&quot;3&quot;]]},{&quot;frame&quot;:&quot;n2-modulation.f03&quot;,&quot;value&quot;:&quot;0.60&quot;,&quot;alt&quot;:&quot;调制比 0.60：线电压的加权畸变率，两电平为 0.281 %，三电平为 0.154 %；三电平的线电压用到 5 个电平。&quot;,&quot;readouts&quot;:[[&quot;畸变率，两电平&quot;,&quot;0.281 %&quot;],[&quot;畸变率，三电平&quot;,&quot;0.154 %&quot;],[&quot;线电压电平数&quot;,&quot;5&quot;]]},{&quot;frame&quot;:&quot;n2-modulation&quot;,&quot;value&quot;:&quot;0.84&quot;,&quot;alt&quot;:&quot;调制比 0.84：线电压的加权畸变率，两电平为 0.245 %，三电平为 0.109 %；三电平的线电压用到 5 个电平。&quot;,&quot;readouts&quot;:[[&quot;畸变率，两电平&quot;,&quot;0.245 %&quot;],[&quot;畸变率，三电平&quot;,&quot;0.109 %&quot;],[&quot;线电压电平数&quot;,&quot;5&quot;]]},{&quot;frame&quot;:&quot;n2-modulation.f05&quot;,&quot;value&quot;:&quot;1.00&quot;,&quot;alt&quot;:&quot;调制比 1.00：线电压的加权畸变率，两电平为 0.239 %，三电平为 0.117 %；三电平的线电压用到 5 个电平。&quot;,&quot;readouts&quot;:[[&quot;畸变率，两电平&quot;,&quot;0.239 %&quot;],[&quot;畸变率，三电平&quot;,&quot;0.117 %&quot;],[&quot;线电压电平数&quot;,&quot;5&quot;]]}]}"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/n2-modulation.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/n2-modulation.zh-CN.svg" alt="加权畸变率随调制比变化的两条曲线：两电平逆变桥缓慢下降，三电平逆变桥起初高于它，随后降到它下面，最后不到它的一半" loading="lazy"></picture></figure>

*图 4　线电压的加权畸变率。在 AIPE 网站上可以改变调制比。*

加权畸变率把每个谐波除以它的次数，正如电感所做的那样，所以它衡量的是纹波电流。调制比高时，桥臂的调制波大部分时间远离零，桥臂在中点和一条母线之间切换：第三个电平正是在这里起作用。

调制比低时，三电平的线电压只用到五个电平中的三个。好处随之缩小，到图 4 最低的一档就没有了。

## 代价：一个需要平衡的中点

<figure class="afig academy-figure"><picture><source media="(max-width: 600px)" srcset="/assets/academy/power-electronics/rectifiers-and-inverters/n2-midpoint.zh-CN.narrow.svg"><img src="/assets/academy/power-electronics/rectifiers-and-inverters/n2-midpoint.zh-CN.svg" alt="一条在一个输出周期内围绕零摆动三次的曲线：流入直流母线中点的电流" loading="lazy"></picture></figure>

*图 5　流入母线中点的电流，按每个载波周期取平均。*

只要某个桥臂接在中点上，它的相电流就流入或流出中点。在一个输出周期里这些电流相互抵消，但并非每一时刻都抵消：剩下的部分以三倍输出频率摆动，使两个半母线电压此起彼伏。电容必须足够大，控制还必须使两个半母线电压的平均值保持相等。

每一种多电平电路都有这样一项任务。飞跨电容桥臂用一只随开关浮动的电容得到中间电平，这只电容的电压必须保持在母线电压的一半。级联 H 桥把若干全桥串联起来，每个全桥都有自己的直流电源，这些电源必须彼此隔离。

## 算例

前面各课的逆变器，母线仍是 800 V，把两电平桥臂换成三电平桥臂。载波频率相同，所以三电平桥臂的每只开关动作的次数约为原来的一半。电感仍是 2.5 mH；母线电容是假设的。

1. 开关阻断 400 V，而不是 800 V。
2. 相电压的最大谐波：44 V，而不是 118 V。
3. 纹波电流有效值：0.33 A，而不是 0.74 A。用 1.1 mH 的电感就能得到原来的纹波。
4. 中点电流：有效值 7.8 A，频率 150 Hz。
5. 母线每一半用 1000 μF 时，实验算出每个半母线电压的峰峰摆幅为 11.7 V。从中点看，两只电容是并联的。

以上是对理想开关的计算，没有平衡控制，不是测量值，也不代表任何产品。

## 动手试试

```sh
python labs/power-electronics/multilevel_inverter.py
python labs/power-electronics/multilevel_inverter.py --power-factor 0.5
python labs/power-electronics/multilevel_inverter.py --link-capacitance 470e-6
```

脚本只需要 Python，不使用任何 AIPE 工具。它求出三电平桥臂的每一个开关时刻，并把由这些时刻得到的中点电流与由占空比得到的中点电流相互核对。

先预测：以 0.5 的功率因数传输同样的功率。中点电流上升还是下降？

## 自测

1. 五电平桥臂接在 6 kV 的母线上。每只开关要阻断多高的电压？
2. 两个这样的桥臂之间的线电压有多少个电平？
3. 三电平逆变桥的输出频率为 60 Hz。它的中点电流以什么频率摆动？
4. 两电平逆变桥为满足纹波要求需要 4 mH。母线电压和开关频率相同的三电平逆变桥，加权畸变率是它的 0.45。用多大的电感能得到同样的纹波？
5. 为什么调制比低时第三个电平没有用处？

<details markdown="1"><summary>答案</summary>

1. 6 kV/4 = 1.5 kV。
2. 2 × 5 − 1 = 9。
3. 输出频率的三倍：180 Hz。
4. 0.45 × 4 mH = 1.8 mH。
5. 调制波始终离零很近，每个桥臂大部分时间停在中点，线电压永远到不了最外面的两个电平。它的脉冲只有两电平逆变桥的一半高，却宽一倍。伏秒数相同，所以纹波电流没有得到好处。

</details>

## AIPE 中的应用

[AIPE Electrical Design](https://github.com/AIPE-Labs/AIPE-Electrical-Design/blob/v0.6.0/docs/three-phase-inverter.md) 为本课用来对比的两电平逆变器建了模型；v0.6.0 版没有多电平电路，编写本课时阅读了这个版本，没有运行。目前没有任何 AIPE 工具计算三电平桥臂、中点电流或平衡控制。本课的实验沿用前面几课逆变器的载波和工作点，不使用任何 AIPE 工具。

## 参考资料

延伸阅读；本课没有转载以下任何内容。书目信息尚未联网核对。

- A. Nabae, I. Takahashi, H. Akagi, "A new neutral-point-clamped PWM inverter", IEEE Transactions on Industry Applications, vol. IA-17, 1981.
- D. G. Holmes, T. A. Lipo, *Pulse Width Modulation for Power Converters: Principles and Practice*, Wiley-IEEE Press, 2003：多电平逆变器的载波调制。
- MIT 6.622 — Power Electronics (Spring 2023), https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/

本课由 AIPE Academy 参照上述课程的学术范围独立编写。MIT OpenCourseWare 是外部教育资源，按其自身许可发布（一般为 CC BY-NC-SA 4.0）。AIPE Academy 与 MIT 没有隶属关系，也未获其背书。

上一课：[输出滤波器：L、LC 与 LCL](/academy/power-electronics/output-filters-l-lc-lcl-zh/)。下一课：[导通损耗与开关损耗的估算](/academy/power-electronics/conduction-and-switching-loss-estimation-zh/)。

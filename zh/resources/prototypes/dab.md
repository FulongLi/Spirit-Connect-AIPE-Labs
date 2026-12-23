---
layout: default
title: DAB 变换器工程工作流
lang: zh
permalink: /zh/resources/prototypes/dab/
description: 由 AIPE-Workflows 执行的 10 kW 双有源桥仿真驱动工程工作流——解析设计、ngspice 开关仿真、控制基线、由波形驱动的磁件设计、器件筛选、散热设计、Gmsh/Elmer 有限元校核、FreeCAD 几何与可复现的评审包。PCB 电路板已生成，但没有一块通过检查；没有任何实测或实物。
---
{%- assign wf = site.data.registry_start.start | where: "capability", "aipe.workflows" | first -%}
{%- assign pcb = site.data.registry_start.start | where: "capability", "aipe.pcb-agent" | first -%}
{%- assign wf_repo = "https://github.com/AIPE-Labs/AIPE-Workflows/blob/" | append: wf.release -%}

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='workflows' %}
    <h1>DAB 变换器工程工作流</h1>
    <p class="lead">一台 10 kW、800 V→400 V、100 kHz 的双有源桥，经 AIPE 工作流引擎完成：需求 → 单移相解析设计 → 已执行的 ngspice 开关仿真 → 由波形驱动的磁件、器件与热设计 → Gmsh/Elmer 场校核与 FreeCAD 几何 → 带证据的 Core 工程状态 → 评审包。一张带检查点的任务图共十八个任务，每个任务由一个专业 AIPE 仓库的已发布版本计算。普通运行执行其中十五个；三块布线电路板属于长时间构建。成熟度：<strong>原型</strong>（解析、软件、电路仿真和场仿真检查门通过；CAD/PCB 检查门在普通运行中为“部分”，在构建布线电路板时为“未通过”，因为没有一块板通过检查；不声明任何实测或硬件认证）。</p>
    <p class="small db-figure-note">本页对应 AIPE-Workflows {{ wf.release }} 和 AIPE-PCB-Agent {{ pcb.release }}。所有数字都是模型结果：解析公式、厂商数据或已执行的仿真。没有一个是实测值。</p>
  </div>
</header>

<section class="section"><div class="container">
  <h2>同一工作流的两份记录</h2>
  <div class="grid grid-two">
    <div class="card"><h3>Linux 参考运行，基于已发布版本</h3><p>2026 年 12 月 15 日在持续集成中生成，运行在 GitHub 的 Ubuntu 24.04 机器上，每个能力都从其发布标签安装（ngspice 42、Gmsh 4.15.2、Elmer FEM 26.2、FreeCAD 1.1.3、KiCad 10.0.9）。十八个任务中有十五个得到结果。每次推送，持续集成都会重复这次运行；只要有任何输出值与参考值相差超过 1e-6，就判为失败。</p></div>
    <div class="card"><h3>2026 年 10 月 21 日的 Windows 记录</h3><p>在一台 Windows 11 工作站上记录，使用 ngspice 47 和没有标签的开发版代码：当时任务图的全部十四个任务。记录保持原样。其中十三个任务在 Linux 上重新执行；第十四个任务检查的是事先生成的电路板，现已不存在。</p></div>
  </div>
  <p class="small db-figure-note"><a href="{{ wf_repo }}/docs/reproducibility.md" rel="noopener">如何重复这次运行，以及两份记录的对比（英文）↗</a></p>
</div></section>

<section class="section section-alt"><div class="container">
  <h2>当前可运行的内容</h2>
  <div class="grid">
    <div class="card"><h3>解析设计与控制</h3><p>AIPE-Electrical-Design 中的无损单移相模型：22.5° 移相、35 µH 与 2:1 匝比传输 10 kW，串联电流有效值 13.68 A、峰值 14.29 A。控制基线的电流环穿越频率为 2 kHz、相位裕度 93.65°，电压环为 300 Hz、60.00°。其被控对象规律与短时 ngspice 运行对照：在 Linux 参考运行中最大相对误差为 0.05 %，限值为 3 %。</p></div>
    <div class="card"><h3>已执行的开关仿真</h3><p>ngspice 运行自动生成的一级（理想）模型：输出 9 996.99 W，串联电流有效值 13.678 A，并做了时间步长检查。二级行为模型给出输入 9 694.4 W、输出 9 608.0 W、总损耗 131.2 W。它的波形供后续所有阶段使用。</p></div>
    <div class="card"><h3>由波形驱动的磁件、器件与散热</h3><p>AIPE-Magnetics-Design 使用 AIPE-Magnetics-Database 的目录数据，根据已执行的电流波形选出 E 70/33/32 磁芯、20:10 匝：损耗 35.05 W（磁芯 19.14 W、铜损 15.91 W），热点温升 63.1 K。AIPE-Semiconductor-Database 为原边桥选出 C4MS047120K、为副边桥选出 C3M0025065K，按厂商模型数据每个开关损耗 9.04 W 和 17.45 W，八个器件合计 105.98 W。AIPE-Thermal-Design 比较散热方案；最优的液冷板方案结温为 63.0 °C。</p></div>
    <div class="card"><h3>场校核与几何</h3><p>AIPE-Field-Simulation 用 Gmsh 和 Elmer 计算变压器窗口和所选散热器。AIPE-CAD-Agent 根据同一份工程状态在 FreeCAD 中建立变压器和散热器的几何。这四个任务都包含在 Linux 参考运行和每次持续集成运行中。</p></div>
    <div class="card"><h3>PCB：已生成，未通过检查</h3><p>普通运行会用 AIPE-PCB-Agent 和 KiCad 做两次部分构建：把本次运行选出的器件放到原边板和副边板上，ERC 没有错误也没有警告。此时没有布线，也没有运行 DRC，所以它们不算电路板。三块布线电路板是单独的长时间任务，见下表。</p></div>
    <div class="card"><h3>证据与评审包</h3><p>每个任务返回一份执行信封，带工具版本、产物哈希和数值校验；结果以证据形式写入 AIPE-Core 工程状态：Linux 参考运行中有十三个状态版本、十四条证据记录。运行状态为 <code>completed_with_blocked</code>，因为三块布线电路板没有启动。<code>aipe-workflows report</code> 生成 JSON、Markdown 和 HTML 评审包；<code>iterate</code> 和 <code>reconcile</code> 记录模块之间的反馈回路。</p></div>
  </div>
</div></section>

<section class="section"><div class="container">
  <h2>安装与运行</h2>
  <p>引擎本身可以直接从发布标签安装，不需要克隆仓库，也不需要专业软件包或求解器：</p>
  {% include registry-quickstart.html id='aipe.workflows' lang='zh' %}
  <p>运行 DAB 工作流需要各专业软件包的发布版本和 ngspice；有限元、CAD 和 PCB 任务还需要 Gmsh、Elmer、FreeCAD 和 KiCad 10。缺少某个软件包或工具时，引擎会把对应任务记为 blocked 并写明原因，它所属的检查门不会通过。不会用任何虚构结果代替。</p>
<pre><code>aipe-workflows plan   examples/dab-10kw/specification.yaml --checkouts ../releases   # what would run, what is blocked and why
aipe-workflows run    examples/dab-10kw/specification.yaml --checkouts ../releases --run-dir runs/dab
aipe-workflows status runs/dab        # executed / not_executed / failed, as JSON
aipe-workflows verify runs/dab &amp;&amp; aipe-workflows report runs/dab
aipe-workflows compare examples/dab-10kw/results-linux runs/dab</code></pre>
  <p class="small">从空目录开始的完整、经过测试的命令序列见 <a href="{{ wf_repo }}/docs/reproducibility.md" rel="noopener">docs/reproducibility.md（英文）↗</a>；各能力发布版本的安装见 <a href="{{ wf_repo }}/docs/usage.md" rel="noopener">docs/usage.md（英文）↗</a>。其他能力：<a href="{{ '/zh/start/' | relative_url }}">按任务找工具</a>。</p>
</div></section>

<section class="section section-alt"><div class="container">
  <h2>示例结果</h2>
  <p>两份记录的主要数值，取自 AIPE-Workflows {{ wf.release }} 的可复现性报告。两份记录的设计决策完全相同：同样的磁芯和匝数、同样的两个器件，最优散热方案都是液冷板。</p>
  <table>
    <thead><tr><th>量</th><th>Linux 参考运行，ngspice 42</th><th>Windows 记录，ngspice 47</th></tr></thead>
    <tbody>
      <tr><td>解析 SPS：功率、移相、电流有效值与峰值</td><td>10 000 W、22.5°、13.6775 A、14.2857 A</td><td>相同</td></tr>
      <tr><td>一级：输出功率</td><td>9 996.988 W</td><td>9 996.813 W</td></tr>
      <tr><td>一级：串联电流有效值</td><td>13.677976 A</td><td>13.677914 A</td></tr>
      <tr><td>二级：输入 / 输出功率</td><td>9 694.384 W / 9 607.951 W</td><td>9 694.202 W / 9 607.835 W</td></tr>
      <tr><td>二级：总损耗</td><td>131.226 W</td><td>131.658 W</td></tr>
      <tr><td>控制环穿越频率与相位裕度</td><td>2 000 Hz / 93.65°，300 Hz / 60.00°</td><td>相同</td></tr>
      <tr><td>变压器磁芯 / 铜 / 总损耗</td><td>19.1377 / 15.9079 / 35.0456 W</td><td>19.1377 / 15.9079 / 35.0457 W</td></tr>
      <tr><td>每个开关的器件损耗，原边 / 副边</td><td>9.0446 / 17.4493 W</td><td>9.0419 / 17.4462 W</td></tr>
      <tr><td>八个器件的半导体损耗</td><td>105.975 W</td><td>105.952 W</td></tr>
      <tr><td>最优散热方案下的结温</td><td>63.043 °C</td><td>63.040 °C</td></tr>
    </tbody>
  </table>
  <p>两份记录共有 2 875 个输出值，其中 1 998 个完全相同，819 个相差小于 1e-3，58 个相差更大。这 58 个是 ngspice 运行的残差和采样极值，以及由它们导出的量；报告逐组做了解释。</p>
  <p><strong>只有 Windows 记录给出的数字。</strong>八个开关全部零电压开通；器件峰值电压约 810 V 和 412 V；控制环最差相位裕度 55.4°；变压器漏感 1.55 µH，窗口有限元结果为 1.48 µH；散热器有限元热点 59.6 °C、0.562 K/W，关联式结果为 0.518 K/W；强制风冷和自然冷却的结温为 64.3 °C 和 79.2 °C；CAD 散热器质量 0.275 kg。本页最后一次核对这些数字是在 2026 年 12 月 12 日，对照 AIPE-Workflows v0.3.0。{{ wf.release }} 版本在持续集成中重新执行这些任务，并与 Linux 参考运行比较，但它的可复现性报告没有重新列出这些数字。</p>
  <p>器件参数为厂商给出的数据手册值、模型值或已标注的假设，不是测量值；热与有限元的换热系数为关联式输入，不是 CFD 结果；CAD 检查中的间距要求是调用方给定的示例输入。</p>
</div></section>

<section class="section"><div class="container">
  <h2>布线电路板：没有一块通过检查</h2>
  <p>三块 KiCad 电路板（原边功率板、副边功率板、控制板）由 <a href="https://github.com/AIPE-Labs/AIPE-PCB-Agent">AIPE-PCB-Agent</a> {{ pcb.release }} 按本次运行选出的器件生成。每块板的构建需要 40 到 100 分钟，只有加上 <code>run --with-long</code> 才会启动；持续集成每周构建一次。以下是 2026 年 12 月 15 日用 KiCad 10.0.9 构建的结果：</p>
  <table>
    <thead><tr><th>电路板</th><th>结果</th><th>未连接项</th><th>ERC 错误 / 警告</th><th>DRC 错误 / 警告</th><th>布线器停止原因</th></tr></thead>
    <tbody>
      <tr><td>原边功率板（C4MS047120K）</td><td><code>generated_not_clean</code></td><td>757 中的 26</td><td>0 / 0</td><td>0 / 18</td><td>自行完成</td></tr>
      <tr><td>副边功率板（C3M0025065K）</td><td><code>generated_not_clean</code></td><td>772 中的 23</td><td>0 / 0</td><td>0 / 18</td><td>自行完成</td></tr>
      <tr><td>控制板</td><td><code>generated_not_clean</code></td><td>553 中的 52</td><td>0 / 0</td><td>0 / 39</td><td>达到时间上限</td></tr>
    </tbody>
  </table>
  <p>因此每个任务都记为失败；对包含它们的运行，<code>cad_pcb</code> 检查门为<strong>未通过</strong>：运行了，但没有通过。普通运行不启动它们，检查门为<strong>部分</strong>。控制板的布线器是被时间上限停止的，所以它的未连接数取决于机器速度；AIPE-PCB-Agent 见到过 24 到 61。DRC 警告是悬空走线。电路板只在桥臂 MOSFET 上跟随本次运行；线宽、栅极驱动、间距等级、散热器和磁件都来自 AIPE-PCB-Agent 自己的需求文件。</p>
  <p>这些只是在所记录规则集下对生成文件的 CAD 陈述，并不表示电路板正确、完整或可以制造。没有制板，没有通电，也没有测量。</p>
  <p class="small">2026 年 10 月的 Windows 记录检查的是事先生成的电路板，当时报告 82 / 81 / 499 个未连接项和 22 / 2 / 0 个 DRC 错误。该任务已在 AIPE-Workflows 0.5.0 中移除；那些数字描述的是更早的电路板，不是上表中的这些。</p>
</div></section>

<section class="section section-alt"><div class="container">
  <h2>未声明的内容</h2>
  <p>没有 CFD，没有运行厂商 SPICE 模型（三级），没有实验室测量，也没有硬件认证。需要人或实验室参与的三个检查门为 <code>not_run</code>，引擎从不替它们下结论。此前的解析教学系列仍可查阅：<a href="{{ '/zh/resources/blog/' | relative_url }}">教程列表 →</a></p>
</div></section>

---
layout: default
title: 固态变压器设计参考
lang: zh
permalink: /zh/resources/prototypes/sst/
description: 模块化固态变压器（SST）的设计构想与阅读路径。目前没有任何 AIPE 工具能设计 SST；本页链接到解析文章系列和已经可以运行的 DAB 工作流。
---

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='workflows' %}
    <h1>固态变压器</h1>
    <p class="lead">模块化 SST 的设计构想与阅读路径，从变换器单元到系统集成与控制。</p>
    <p class="small db-figure-note">目前没有任何 AIPE 工具为 SST 执行这些设计步骤。现有的是解析文章系列，以及只覆盖隔离级的 DAB 工作流。</p>
  </div>
</header>

<section class="section"><div class="container"><p><a href="{{ '/zh/resources/blog/three-stage-solid-state-transformer/' | relative_url }}">阅读完整的三级 SST 学习系列 →</a></p><p>这些文章是解析教学草稿，写明了各自的假设，并区分计划中的模型和硬件与已完成的验证。</p></div></section>

<section class="section">
  <div class="container">
    <h2>为什么选择固态变压器？</h2>
    <p class="lead">
      固态变压器用紧凑、可控的电力电子取代笨重的工频变压器，
      可以实现双向功率流动、电压调节，并直接接入可再生能源、储能与直流负荷。
    </p>
    <div class="grid">
      <div class="card">
        <h3>多级架构</h3>
        <p>AC-DC 整流、隔离 DC-DC 变换（例如双有源桥）与 DC-AC 逆变。各级需要针对整台 SST 的任务工况一起设计。</p>
      </div>
      <div class="card">
        <h3>模块化单元设计</h3>
        <p>级联 H 桥或模块化多电平单元。器件选型、磁性元件设计和热平衡要在所有模块上同时成立。</p>
      </div>
      <div class="card">
        <h3>中压运行</h3>
        <p>中压设计中，绝缘配合、dv/dt 管理和模块均压都需要专门的工程设计与验证。</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <span class="section-kicker">构想 · 尚未实现</span>
    <h2>SST 设计需要的步骤</h2>
    <p class="lead section-lead-spaced">这些是一套完整的 SST 设计流程必须覆盖的步骤。目前没有任何一步由 AIPE 工具执行。</p>
    <div class="grid">
      <div class="card">
        <h3>拓扑探索</h3>
        <p>针对隔离级，比较 DAB、LLC 与谐振 CLLC 单元的效率、功率密度和故障容错。AIPE 没有拓扑筛选功能。</p>
      </div>
      <div class="card">
        <h3>控制协同设计</h3>
        <p>单元级软开关与均流、级间电压调节，以及系统级功率流动控制。AIPE 只有单台 DAB 的控制基线。</p>
      </div>
      <div class="card">
        <h3>验证与反馈</h3>
        <p>每个模块的测试方案（效率映射、热循环、故障注入），以及把实测结果反馈到模型中。AIPE 没有任何实测数据，也不生成测试方案。</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>目前已有的内容</h2>
    <div class="grid grid-two">
      <div class="card">
        <h3>SST 文章系列</h3>
        <p>关于三级结构、高频变压器和系统集成的解析教学文章，各自写明了假设。</p>
        <p class="small"><a href="{{ '/zh/resources/blog/three-stage-solid-state-transformer/' | relative_url }}">三级 SST 系列 →</a></p>
      </div>
      <div class="card">
        <h3>DAB 工作流</h3>
        <p>一套已执行的 10 kW 双有源桥工作流：解析设计、电路仿真、磁件、器件、散热、场校核与几何。它覆盖的是一台隔离 DC-DC 变换器，不是 SST。</p>
        <p class="small"><a href="{{ '/zh/resources/prototypes/dab/' | relative_url }}">DAB 变换器工程工作流 →</a> · <a href="{{ '/zh/start/' | relative_url }}">按任务找工具</a></p>
      </div>
    </div>
  </div>
</section>

---
layout: default
title: 晶体管数据库
lang: zh
permalink: /zh/database/transistors/
description: AIPE 半导体数据库 —— 163 条 Wolfspeed SiC 器件记录，由厂商仿真模型重建，带单位、工况、来源与权利状态；提供损耗评估、只读器件页面和 MCP 服务。目前还没有实验室测量数据。
---

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='data' %}
    <h1>晶体管数据库</h1>
    <p class="lead">带单位、工况、来源与权利状态的功率半导体器件记录。目前收录的是 Wolfspeed SiC 的模型数据，还没有实验室测量数据。</p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://aipe-labs.github.io/AIPE-Semiconductor-Database/" rel="noopener">打开器件页面 ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database" rel="noopener">GitHub ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/CONTRIBUTING.md" rel="noopener">贡献数据 ↗</a>
    </div>
    <p class="small db-figure-note">AIPE Semiconductor Database v3.4.1，2026 年 12 月 9 日发布。本页数字均取自该版本。</p>
  </div>
</header>

<section class="section">
  <div class="container">
    <h2>现在有什么</h2>
    <p class="lead section-lead-spaced">
      一家厂商、一种技术，而且只有模型值。下面的数字就是全部内容。
    </p>
    <div class="grid">
      <div class="card">
        <h3>163 条器件记录</h3>
        <p>全部是 Wolfspeed SiC：119 个分立器件和 44 个模块模型，由厂商的仿真模型文件重建。它们是模型值，不是实测值。</p>
      </div>
      <div class="card">
        <h3>19 条数据手册候选记录</h3>
        <p>从 Infineon、onsemi、ROHM、STMicroelectronics、Microchip 和 Wolfspeed 的数据手册转录，尚未审核。只有这些记录带有电压和电流额定值。</p>
      </div>
      <div class="card">
        <h3>0 条实验室测量</h3>
        <p>目前没有任何实测数据可以印证这些数值。实测数据的贡献通道已经开放。</p>
      </div>
    </div>

    <div class="grid">
      <div class="card">
        <h3>每条记录都有</h3>
        <ul class="db-spec-list">
          <li><b>静态导通特性</b> <span>导通压降随电流和温度变化</span></li>
          <li><b>反向导通与反向恢复</b> <span>第三象限</span></li>
          <li><b>开关能量</b> <span>E<sub>on</sub>、E<sub>off</sub> 表</span></li>
          <li><b>热阻抗</b> <span>结到壳</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>所有记录都没有</h3>
        <ul class="db-spec-list">
          <li><b>电容、E<sub>oss</sub></b> <span>163 个器件中 0 个</span></li>
          <li><b>栅极电荷</b> <span>163 个器件中 0 个</span></li>
          <li><b>额定值、SOA、可靠性</b> <span>19 条候选记录中有部分额定值</span></li>
          <li><b>GaN、IGBT、硅器件</b> <span>没有</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>每个数值都带</h3>
        <ul class="db-spec-list">
          <li><b>单位</b> <span>SI</span></li>
          <li><b>工况</b> <span>按来源给出的条件</span></li>
          <li><b>数据类别</b> <span>厂商模型、数据手册转录或实测</span></li>
          <li><b>来源与权利状态</b> <span>逐条记录</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <h2>怎么用</h2>
    <div class="grid grid-two">
      <div class="card">
        <h3>在浏览器里看</h3>
        <p>一个只读页面，向人展示同样的记录。</p>
        <p class="small"><a href="https://aipe-labs.github.io/AIPE-Semiconductor-Database/" rel="noopener">器件页面 ↗</a></p>
        <h3>损耗评估</h3>
        <p>根据 Component Stress 记录，软件包可以计算一个开关位置的导通损耗和开关损耗，支持任意数量的器件并联，可以针对单个工作点或一组工作点，并把并联数量作为搜索变量来筛选器件。反向恢复不参与评估，只有带数据手册额定值的器件才会参与排序。记录无法支撑的量会报告为缺口，不会估算。</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/loss-evaluation.md" rel="noopener">损耗评估文档（英文）↗</a> · <a href="{{ '/zh/start/' | relative_url }}">按任务找工具</a></p>
      </div>
      <div class="card">
        <h3>用 Python、命令行或 AI 智能体</h3>
        {% include registry-quickstart.html id='aipe.semiconductor-database' lang='zh' %}
        <p class="small">命令取自 AIPE Registry 的声明。<a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/agents.md" rel="noopener">智能体配置说明（英文）↗</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>权利与局限</h2>
    <div class="grid">
      <div class="card">
        <h3>是模型值，不是实测值</h3>
        <p>每条记录都标记为厂商模型数据。软件包算出的任何损耗结果，目前都没有实测数据作为依据。</p>
      </div>
      <div class="card">
        <h3>Wolfspeed 模型数据</h3>
        <p>依据仓库所有者 2026 年 12 月 8 日的判断进行再分发。没有指明许可证，也没有厂商许可的记录。模型数据的来源和所有者是 Wolfspeed；AIPE 与 Wolfspeed 没有隶属关系，也未获其认可。</p>
      </div>
      <div class="card">
        <h3>其他权利</h3>
        <p>数据手册候选记录：权利尚未确定。代码：MIT。AIPE 自己的数据层：在 AIPE 拥有权利的范围内采用 CC BY 4.0。权利人可以通过 issue 要求更正或移除。</p>
      </div>
    </div>
    <p class="small db-figure-note">
      详见<a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/LICENSING.md" rel="noopener">许可与数据权利（英文）↗</a> ·
      <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/limitations.md" rel="noopener">局限说明（英文）↗</a>。
    </p>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <span class="section-kicker">规划中 · 目前尚未收录</span>
    <h2>目标记录格式</h2>
    <p class="lead section-lead-spaced">
      只有料号和几个标称数值，不足以设计一台变换器。目标是把每个器件都存成带测试条件的<em>曲线与波形</em>。
      下面的图用来说明这种格式，是示意图，不是数据库里的数据。
    </p>

    <div class="db-figure-wide">
      {% include fig-transistor-dpt.html lang=page.lang %}
    </div>

    <div class="db-figure-grid">
      {% include fig-transistor-iv.html lang=page.lang %}
      {% include fig-transistor-cv.html lang=page.lang %}
    </div>

    <div class="db-figure-grid">
      {% include fig-transistor-esw.html lang=page.lang %}
      {% include fig-transistor-zth.html lang=page.lang %}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>贡献实测数据</h2>
    <p class="lead">
      高校、企业、实验室和器件厂商都可以按 CC BY 4.0 或 CC0 贡献实测数据。不需要使用 git：把原始文件存入能分配 DOI 的平台，再填写 issue 表单即可。每份贡献都保留贡献者、许可证和原始文件，并由人工审核。
    </p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/issues/new?template=contribute-data.yml" rel="noopener">贡献数据 ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.4.1/docs/wanted-measurements.md" rel="noopener">需要的测量（英文）↗</a>
      <a class="btn btn-ghost" href="{{ '/zh/database/magnetics/' | relative_url }}">磁性元件数据库</a>
    </div>
  </div>
</section>

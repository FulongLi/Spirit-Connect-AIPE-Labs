---
layout: default
title: 磁性元件数据库
lang: zh
permalink: /zh/database/magnetics/
description: AIPE 磁性元件数据库 v0.5.0 —— 开放、可溯源的软磁材料属性、磁芯尺寸，以及实测磁芯损耗、磁导率与 B-H 数据表，统一采用 SI 单位；提供在线数据浏览器、Hugging Face 数据集和只读 MCP 服务。
---

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='data' %}
    <h1>磁性元件数据库</h1>
    <p class="lead">面向电力电子的开放软磁数据：材料属性、磁芯尺寸，以及实测的损耗、磁导率和 B-H 数据表。每个数值都带有来源、许可证和数据类别，统一使用 SI 单位。</p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://aipe-labs.github.io/AIPE-Magnetics-Database/" rel="noopener">打开数据浏览器 ↗</a>
      <a class="btn btn-ghost" href="https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset" rel="noopener">Hugging Face 数据集 ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database" rel="noopener">GitHub ↗</a>
    </div>
    <p class="small db-figure-note">AIPE Magnetics Database v0.5.0，2026 年 12 月 9 日发布，目前为原型阶段。本页数字均取自该版本。</p>
  </div>
</header>

<section class="section">
  <div class="container">
    <h2>这一版有什么</h2>
    <p class="lead section-lead-spaced">
      数据来自 11 个开放数据源（共调研了 39 个），包括 Princeton MagNet、Paderborn LEA、OpenMagnetics MAS 和 HEFMAG，
      统一换算为 SI 单位，并在不同来源之间去重。
    </p>
    <div class="grid">
      <div class="card">
        <h3>1,164 种材料</h3>
        <p>铁氧体、粉芯、非晶与纳米晶牌号，同一材料在不同来源中的记录已合并。</p>
      </div>
      <div class="card">
        <h3>21,237 个磁芯</h3>
        <p>2,294 种磁芯形状和 18,943 个厂商料号，包含尺寸、材料与气隙。</p>
      </div>
      <div class="card">
        <h3>1,764 张测量数据表</h3>
        <p>可取回的数据共 867,331 行，涵盖磁芯损耗、复磁导率、介电常数和 B-H 数据，其中 621,066 行是独立的实验测量。</p>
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
        <p>搜索材料，绘制损耗、磁导率和 B-H 曲线，浏览磁芯形状与料号，并查看每个数值的来源。</p>
        <p class="small"><a href="https://aipe-labs.github.io/AIPE-Magnetics-Database/" rel="noopener">数据浏览器 ↗</a></p>
      </div>
      <div class="card">
        <h3>作为数据集加载</h3>
        <p>原始文件、规范化记录和 Parquet 表发布在 Hugging Face，可用 <code>datasets</code> 库直接加载。Hugging Face 上 2026 年 11 月 27 日的版本对应 v0.4 的数据，v0.5.0 为磁芯形状记录新增的细节尚未包含在内。</p>
        <p class="small"><a href="https://huggingface.co/datasets/AIPE-Labs/AIPE-Magnetics-Dataset" rel="noopener">AIPE-Labs/AIPE-Magnetics-Dataset ↗</a></p>
      </div>
      <div class="card">
        <h3>用 Python 或命令行查询</h3>
        <p>提供只读的 Python API 和命令行工具。安装包自带已提交的数据，安装后可离线查询。</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database#python--cli-quick-start" rel="noopener">GitHub 上的快速上手 ↗</a></p>
      </div>
      <div class="card">
        <h3>交给 AI 智能体</h3>
        <p>本地运行的只读 MCP 服务，并提供 Claude Code 与 Codex 插件。工具返回带单位和来源的记录，不会写入任何文件。</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database#use-with-ai-agents" rel="noopener">GitHub 上的智能体配置说明 ↗</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>一条记录里有什么</h2>
    <p class="lead section-lead-spaced">
      记录分为三类，彼此分开：材料、磁芯和测量数据表。实验测量、厂商数据手册曲线和拟合参数从不混在一起。
    </p>
    <div class="grid">
      <div class="card">
        <h3>材料</h3>
        <ul class="db-spec-list">
          <li><b>饱和磁密</b> <span>1,130 种材料</span></li>
          <li><b>初始磁导率</b> <span>789 种材料</span></li>
          <li><b>来源公布的损耗参数</b> <span>596 种材料，其中 258 种注明频率范围</span></li>
          <li><b>实测磁芯损耗表</b> <span>159 种材料</span></li>
          <li><b>其他（来源有则收录）</b> <span>密度、居里温度、电阻率</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>磁芯</h3>
        <ul class="db-spec-list">
          <li><b>形状系列与规格</b> <span>E、ETD、PQ、RM、环形等</span></li>
          <li><b>尺寸</b> <span>标称值或公差范围</span></li>
          <li><b>标称尺寸齐全</b> <span>2,294 种形状中的 1,904 种；18,943 个料号中的 13,753 个</span></li>
          <li><b>材料与气隙</b> <span>厂商料号，按公布值收录</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>每个数值</h3>
        <ul class="db-spec-list">
          <li><b>来源</b> <span>网址、提交号或 DOI、文件内位置</span></li>
          <li><b>许可证</b> <span>沿用数据源的许可证，不重新授权</span></li>
          <li><b>数据类别</b> <span>实测、数据手册、派生或拟合</span></li>
          <li><b>SI 单位</b> <span>同时保留原始单位</span></li>
          <li><b>测试条件</b> <span>频率、磁密、温度、波形、直流偏置</span></li>
        </ul>
      </div>
    </div>

    <div class="db-figure-wide">
      {% include fig-magnetics-cores.html lang=page.lang %}
    </div>

    <div class="db-figure-grid">
      {% include fig-magnetics-coreloss.html lang=page.lang %}
      <div class="card">
        <h3>设计视图</h3>
        <p>对每种材料和每个磁芯，API、命令行和 MCP 服务都会说明：磁性元件设计所需的各项数据是齐全、部分具备还是缺失，以及原因。设计工具可以据此按“有哪些数据”来挑选材料和磁芯。这里不做任何计算、拟合或插值。</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/design-view.md" rel="noopener">设计视图文档（英文）↗</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <h2>数据库里没有什么</h2>
    <p class="lead section-lead-spaced">
      数据库只提供数据，而且数据并不完整。用于设计之前，请先了解以下几点。
    </p>
    <div class="grid">
      <div class="card">
        <h3>未经 AIPE 验证</h3>
        <p>数值按数据源公布的内容收录。记录通过格式校验，不代表经过实验确认；所有第三方记录均标记为“未审核”。</p>
      </div>
      <div class="card">
        <h3>没有磁芯有效参数</h3>
        <p>磁芯只有尺寸，没有 A<sub>e</sub>、ℓ<sub>e</sub>、V<sub>e</sub>、绕组窗口和质量；许多形状只给出公差范围，没有标称值。只有 5 个人工整理的 TDK 磁芯带有数据手册中的有效参数。</p>
      </div>
      <div class="card">
        <h3>没有绕组和热数据</h3>
        <p>不含漆包线、利兹线、铜箔或绝缘材料的记录，也没有热阻或散热数据。</p>
      </div>
      <div class="card">
        <h3>只有部分材料有损耗数据</h3>
        <p>约一半的材料有来源公布的损耗参数，159 种有实测损耗表，其余材料两者都没有。</p>
      </div>
      <div class="card">
        <h3>81 张 B-H 表缺少数据行</h3>
        <p>81 条由数据手册数字化得到的 B-H 回线只有描述信息，其数据行已无法从上游来源取回。</p>
      </div>
      <div class="card">
        <h3>不做设计和损耗预测</h3>
        <p>损耗模型、拟合和元件选型由 <a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Design" rel="noopener">AIPE-Magnetics-Design ↗</a> 负责，它读取本数据库的数据。</p>
      </div>
    </div>
    <p class="small db-figure-note">
      详见<a href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/provenance-and-limitations.md" rel="noopener">数据来源与局限说明（英文）↗</a>。
    </p>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2>贡献实测数据</h2>
    <p class="lead">
      高校、厂商和实验室都可以提供材料、磁芯和绕制元件的测量数据。不需要使用 git：先把原始文件存入能分配 DOI 的平台，说明授予的许可证（CC BY 4.0 或 CC0），再填写 issue 表单即可。每份数据都由人工审核，不会自动导入。
    </p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/issues/new?template=contribute-data.yml" rel="noopener">贡献数据 ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Magnetics-Database/blob/v0.5.0/docs/contributing-data.md" rel="noopener">贡献流程说明（英文）↗</a>
      <a class="btn btn-ghost" href="{{ '/zh/contact/' | relative_url }}">联系我们</a>
    </div>
    <p class="small db-figure-note">
      相关内容：用于电流测量的<a href="{{ '/zh/resources/prototypes/rogowski-coil/' | relative_url }}">罗氏线圈设计参考</a>。
    </p>
  </div>
</section>

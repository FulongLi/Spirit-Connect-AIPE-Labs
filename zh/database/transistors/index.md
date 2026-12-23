---
layout: default
title: 晶体管数据库
lang: zh
permalink: /zh/database/transistors/
description: AIPE 半导体数据库 —— 由厂商仿真模型重建的 Wolfspeed SiC 器件记录，以及由机器从多家厂商数据手册转录、未经人工审核的数值，带单位、工况、来源与权利状态。数据手册数值的权利尚未确定。目前还没有实验室测量数据。
---
{%- assign db = site.data.semiconductor_database -%}
{%- assign ds = db.datasheet -%}

<header class="hero">
  <div class="container">
    {% include hub-breadcrumb.html category='data' %}
    <h1>晶体管数据库</h1>
    <p class="lead">带单位、工况、来源与权利状态的功率半导体器件记录。目前收录 Wolfspeed SiC 的模型数据，以及由机器从 {{ ds.makers.size }} 家厂商数据手册转录的数值。数据手册数值没有经过人工审核，也还没有实验室测量数据。</p>
    <div class="hero-actions section-actions">
      <a class="btn btn-primary" href="https://aipe-labs.github.io/AIPE-Semiconductor-Database/" rel="noopener">打开器件页面 ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database" rel="noopener">GitHub ↗</a>
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/CONTRIBUTING.md" rel="noopener">贡献数据 ↗</a>
    </div>
    <p class="small db-figure-note">AIPE Semiconductor Database {{ db.release }}，{{ db.released | date: "%Y 年 %-m 月 %-d 日" }}发布。本页数字均取自该版本。</p>
  </div>
</header>

<section class="section">
  <div class="container">
    <h2>现在有什么</h2>
    <p class="lead section-lead-spaced">
      两类可信程度不同的数据，没有任何实测数据。收录并不完整：没有收录的部分列在下面。
    </p>
    <div class="grid">
      <div class="card">
        <h3>{{ db.canonical.total }} 条模型记录</h3>
        <p>全部是 Wolfspeed SiC：{{ db.canonical.discrete }} 个分立器件和 {{ db.canonical.modules }} 个模块模型，由厂商的仿真模型文件重建。它们是模型值，不是实测值。</p>
      </div>
      <div class="card">
        <h3>{{ ds.total }} 条数据手册记录</h3>
        <p>由机器从 {{ ds.makers.size }} 家厂商的数据手册表格中转录，其中 {{ ds.sic_mosfet_discrete }} 条分立 SiC MOSFET、{{ ds.sic_mosfet_module }} 条 SiC MOSFET 模块、{{ ds.igbt_discrete }} 条分立 IGBT、{{ ds.igbt_module }} 条 IGBT 模块，另有 {{ ds.si_mosfet | plus: ds.diode | plus: ds.gan }} 条其他器件。{{ ds.machine_transcribed }} 条只经过一次机器读取。另外 {{ ds.sample_checked }} 条经过第二次机器读取，没有发现差异；发现差异的数据手册仍归在前一类，差异已列出，但没有解决。没有任何一条记录经过人工审核。只以曲线形式给出的数值没有收录。</p>
      </div>
      <div class="card">
        <h3>0 条实验室测量</h3>
        <p>目前没有任何实测数据可以印证这些数值。实测数据的贡献通道已经开放。</p>
      </div>
    </div>
    <p class="small db-figure-note">另有 {{ db.candidates }} 条较早的数据手册转录记录（候选记录），来自 Infineon、onsemi、ROHM、STMicroelectronics、Microchip 和 Wolfspeed，尚未审核。</p>

    <div class="grid">
      <div class="card">
        <h3>各厂商的数据手册记录数</h3>
        <ul class="db-spec-list">
          {%- for m in ds.makers %}
          <li><b>{{ m.name }}</b> <span>{{ m.records }}</span></li>
          {%- endfor %}
        </ul>
        <p class="community-note">厂商是这些数据的来源和所有者。这些记录不是由厂商提供的，也没有得到任何厂商的认可。</p>
      </div>
      <div class="card">
        <h3>数据手册记录没有收录的部分</h3>
        <ul class="db-spec-list">
          <li><b>车规型号</b> <span>{{ ds.partlists.left_out_automotive }} 个型号</span></li>
          <li><b>其他电压等级</b> <span>{{ ds.partlists.left_out_other_voltage_class }} 个</span></li>
          <li><b>停产、最后供货、不推荐使用</b> <span>{{ ds.partlists.left_out_by_status }} 个</span></li>
          <li><b>在预算内没有抽到</b> <span>{{ ds.partlists.left_out_not_drawn_within_budget }} 个 IGBT，属于较早一代或随机抽取未中</span></li>
          <li><b>其他模块拓扑</b> <span>{{ ds.partlists.left_out_other_topology }} 个 IGBT 模块</span></li>
          <li><b>数据手册无法获取</b> <span>{{ ds.partlists.identity_only }} 个，只保留型号</span></li>
          <li><b>曲线</b> <span>没有数字化</span></li>
        </ul>
        <p class="community-note">以上是相对于 Infineon、onsemi、ROHM、Vishay、Wolfspeed 和 Mitsubishi Electric 在各自官网上列出的 {{ ds.partlists.listed }} 个型号统计的，范围是分立 SiC MOSFET、SiC MOSFET 模块，以及分立 IGBT 和 IGBT 模块。其中选取了 {{ ds.partlists.selected }} 个，对应 {{ ds.partlists.datasheets }} 份数据手册。另有 1 个列出的型号是 SiC 二极管模块，不是 MOSFET 模块。<a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/{{ db.release }}/docs/datasheet-coverage.md" rel="noopener">覆盖情况报告（英文）↗</a></p>
      </div>
      <div class="card">
        <h3>尚未收录的厂商</h3>
        <ul class="db-spec-list">
          <li><b>厂商名录</b> <span>{{ db.register.makers }} 家</span></li>
          <li><b>仅占位</b> <span>{{ db.register.placeholders }} 家，尚未收集任何数据</span></li>
          <li><b>官网不允许自动读取</b> <span>{{ db.register.not_readable_automatically }} 家，包括 Fuji Electric 和 Microchip</span></li>
          <li><b>其他技术</b> <span>只有 {{ ds.si_mosfet }} 条硅 MOSFET、{{ ds.gan }} 条 GaN 和 {{ ds.diode }} 条二极管记录</span></li>
        </ul>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/{{ db.release }}/docs/manufacturers.md" rel="noopener">厂商名录（英文）↗</a></p>
      </div>
    </div>

    <div class="grid">
      <div class="card">
        <h3>每条模型记录都有</h3>
        <ul class="db-spec-list">
          <li><b>静态导通特性</b> <span>导通压降随电流和温度变化</span></li>
          <li><b>反向导通与反向恢复</b> <span>第三象限</span></li>
          <li><b>开关能量</b> <span>E<sub>on</sub>、E<sub>off</sub> 表</span></li>
          <li><b>热阻抗</b> <span>结到壳</span></li>
        </ul>
      </div>
      <div class="card">
        <h3>模型记录都没有</h3>
        <ul class="db-spec-list">
          <li><b>电容、E<sub>oss</sub></b> <span>{{ db.canonical.total }} 个器件中 0 个</span></li>
          <li><b>栅极电荷</b> <span>{{ db.canonical.total }} 个器件中 0 个</span></li>
          <li><b>额定值</b> <span>{{ db.canonical.total }} 个器件中 0 个</span></li>
          <li><b>SOA、可靠性</b> <span>两类数据中都没有</span></li>
        </ul>
        <p class="community-note">数据手册记录带有额定值、电容和栅极电荷，前提是数据手册在表格中给出了这些量。有 {{ ds.linked_to_model_record }} 条数据手册记录关联到同一型号的模型记录。对于模块，每个数值都写明它属于哪个元件，以及数据手册是按什么口径给出的（每个开关、每个模块、未说明）；不做任何换算。</p>
      </div>
      <div class="card">
        <h3>每个数值都带</h3>
        <ul class="db-spec-list">
          <li><b>单位</b> <span>SI</span></li>
          <li><b>工况</b> <span>按来源给出的条件</span></li>
          <li><b>数据类别</b> <span>厂商模型、数据手册转录或实测</span></li>
          <li><b>来源与权利状态</b> <span>逐条记录</span></li>
          <li><b>缺失的量</b> <span>标记为缺失，并写明原因</span></li>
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
        <p>根据 Component Stress 记录，软件包可以计算一个开关位置的导通损耗和开关损耗，支持任意数量的器件并联，可以针对单个工作点或一组工作点，并把并联数量作为搜索变量来筛选器件。反向恢复不参与评估，只有带数据手册额定值的器件才会参与排序，评估和筛选目前都还不读取这 {{ ds.total }} 条数据手册记录。记录无法支撑的量会报告为缺口，不会估算。</p>
        <p class="small"><a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/loss-evaluation.md" rel="noopener">损耗评估文档（英文）↗</a> · <a href="{{ '/zh/start/' | relative_url }}">按任务找工具</a></p>
      </div>
      <div class="card">
        <h3>用 Python、命令行或 AI 智能体</h3>
        {% include registry-quickstart.html id='aipe.semiconductor-database' lang='zh' %}
        <p class="community-note">安装的软件包只带数据手册记录的索引。记录的数值在该版本的数据文件 <code>aipe-semiconductor-data-{{ db.release | remove_first: "v" }}.zip</code> 中，通过 <code>AIPE_DEVICES_DATA</code> 读取。</p>
        <p class="small">命令取自 AIPE Registry 的声明。<a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/agents.md" rel="noopener">智能体配置说明（英文）↗</a></p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <h2 id="rights">权利与局限</h2>
    <div class="grid">
      <div class="card">
        <h3>不是实测值，也未经人工审核</h3>
        <p>模型记录是厂商模型数据。数据手册记录是机器转录的结果，没有任何人审核过。软件包算出的任何损耗结果，目前都没有实测数据作为依据。</p>
      </div>
      <div class="card">
        <h3>Wolfspeed 模型数据</h3>
        <p>依据仓库所有者 2026 年 12 月 8 日的判断进行再分发。没有指明许可证，也没有厂商许可的记录。模型数据的来源和所有者是 Wolfspeed；AIPE 与 Wolfspeed 没有隶属关系，也未获其认可。</p>
      </div>
      <div class="card">
        <h3>数据手册数值</h3>
        <p>所有厂商的权利都尚未确定。对于已读过其公开条款的厂商，这些条款限制再利用，并且没有取得同意；仓库所有者决定在如此标注的前提下发布这些数值。AIPE 与任何一家厂商都没有隶属关系，也未获其认可。权利人可以通过 issue 要求更正或移除。</p>
      </div>
    </div>
    <p class="small db-figure-note">AIPE Registry 对这个版本的原文表述（英文）：</p>
    <ul class="small registry-limitations" lang="en">
      {%- for line in db.data_rights %}
      <li>Data: {{ line | escape }} <a href="{{ db.data_rights_basis }}" rel="noopener">basis ↗</a></li>
      {%- endfor %}
      {%- for line in db.registry_limitations %}
      <li>{{ line | escape }}</li>
      {%- endfor %}
    </ul>
    <p class="small">代码：MIT。AIPE 自己的数据层：在 AIPE 拥有权利的范围内采用 CC BY 4.0。</p>
    <p class="small db-figure-note">
      详见<a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/LICENSING.md" rel="noopener">许可与数据权利（英文）↗</a> ·
      <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/datasheet-tier.md" rel="noopener">数据手册记录的制作方法（英文）↗</a> ·
      <a href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/limitations.md" rel="noopener">局限说明（英文）↗</a>。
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
      <a class="btn btn-ghost" href="https://github.com/AIPE-Labs/AIPE-Semiconductor-Database/blob/v3.6.0/docs/wanted-measurements.md" rel="noopener">需要的测量（英文）↗</a>
      <a class="btn btn-ghost" href="{{ '/zh/database/magnetics/' | relative_url }}">磁性元件数据库</a>
    </div>
  </div>
</section>

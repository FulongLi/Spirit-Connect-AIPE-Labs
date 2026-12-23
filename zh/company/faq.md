---
layout: default
title: 常见问题
lang: zh
permalink: /zh/company/faq/
description: 关于 AIPE Labs、llms.txt 与 aipe.md、Coding Agent 接入、开放资源、工程应用与合作方式的常见问题。
---

<header class="hero hero-compact">
  <div class="container">
    <h1>关于 AIPE Labs 的常见问题</h1>
    <p class="lead">了解开放资源索引如何工作、目前有哪些内容，以及开发者、研究人员和企业如何参与。</p>
  </div>
</header>

<section class="section">
  <div class="container">
    <div class="faq-list">
      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">什么是 AIPE Labs？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>AIPE Labs 是由 Spirit Connect 推动的开放电力电子项目。它把领域知识、工程工具、专业智能体、数据集、设计参考和可复现工作流组织起来，让开发者和工程师能够通过自己日常使用的 Coding Agent 调用这些资源。长期目标是构建一个能够贯通器件、变换器与系统层级的 AI 辅助工程平台。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">llms.txt 和 aipe.md 是什么？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p><a href="{{ '/llms.txt' | relative_url }}"><code>llms.txt</code></a> 是面向 AI 智能体的入口：一份简短的公开索引，按工程任务列出 AIPE Labs 发布的内容，并说明每项能力怎么开始、下一步通常用什么。<a href="{{ '/aipe.md' | relative_url }}"><code>aipe.md</code></a> 是完整文件，把所有能力卡片放在一起。同样的内容也有给人看的页面：<a href="{{ '/zh/start/' | relative_url }}">按任务找工具</a>。这两个文件本身都不是模型或独立应用。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">如何在 Claude 或 Codex 中使用？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>把 <strong>https://aipel.co.uk/llms.txt</strong> 粘贴给具备联网能力的 Coding Agent，让它先读取索引，再描述你的任务。例如：“阅读这份 AIPE Labs 索引，找到相关能力，帮我为 100 kHz 变压器选择磁芯材料。”读取公开索引不需要注册 AIPE Labs 账号或申请 API Key。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">需要安装什么吗？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>读取索引不需要安装任何东西。使用某项能力通常需要安装：每项能力都是一个 Python 包，有自己的安装命令，和自检命令一起列在<a href="{{ '/zh/start/' | relative_url }}">按任务找工具</a>页面的“怎么开始”部分。AIPE Core 和 AIPE Magnetics Database 可以直接从 PyPI 安装；两个数据库和 AIPE Magnetics Design 还提供本地 MCP 服务和 Claude Code 插件。能一次安装并统一调度整个生态的插件目前还没有。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">哪些 AI 智能体可以使用 AIPE Labs？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>任何能够读取公开 URL 的 Coding Agent 都可以使用，包括 Claude、Codex、Cursor，以及具备联网能力的智能体框架。实际表现取决于所使用智能体的能力和权限设置。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">AIPE Labs 覆盖哪些工程方向？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>目前范围包括功率半导体器件、电热表征、寿命与可靠性测试、磁性元件、变换器仿真与控制、有限元分析、微电网、光伏储能系统、优化、传感与验证。不同方向的内容成熟度不同，并会随着新资源发布持续扩展。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">哪些内容现在可以使用，哪些仍在建设？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>公开索引以及其中列出的能力已经可以使用。<a href="{{ '/zh/start/' | relative_url }}">按任务找工具</a>页面逐项列出安装命令和自检命令，以及最近一次检查通过的日期。更完整的 AI 辅助工程能力仍在建设中，因此网站会区分已发布资源与规划中的能力。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">AIPE Labs 能替代工程审核和实验验证吗？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>不能。AIPE Labs 用于帮助工程师发现资源、组织分析、自动化重复工作和评估设计方案。尤其涉及安全或产品决策时，输出仍应对照原始数据手册、模型、仿真、适用标准和实验测量进行检查。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">AIPE Labs 免费且开源吗？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>索引可以免费读取。已发布的设计流程各仓库，代码采用 MIT 许可证。并非所有数据都是开放许可的。两个数据库中，AIPE 自己的数据层以 CC BY 4.0 提供，第三方数据沿用其来源的条款。没有指明许可证的地方，数据库会逐个数据集写明：半导体数据库发布的厂商模型数据依据的是仓库所有者自己的判断，没有数据所有者许可的记录；数据手册数值所属厂商的公开条款限制再利用，并且没有取得同意。准确表述见其<a href="{{ '/capabilities/aipe.semiconductor-database.md' | relative_url }}">能力卡片</a>（英文）中的 “Data:” 各行，以及<a href="{{ '/zh/database/transistors/' | relative_url }}#rights">器件数据页</a>。仍在孵化的项目可能有其他条款，请查看各仓库的说明。AIPE、AIPE Labs 和 AI for Power Engineering 这些名称及其标志不在上述许可证范围内。商业工程服务、私有试点和深度集成会单独讨论。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">机密信息和项目数据如何处理？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>读取 AIPE 公开索引不需要把项目数据发送给 AIPE Labs。你输入第三方 Coding Agent 的信息由对应服务商的条款管理，因此未经组织批准，请勿粘贴机密材料。对于直接开展的科研或产业项目，可以针对具体合作约定保密、数据处理、部署和知识产权要求。</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">如何贡献资源或与 AIPE Labs 合作？<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>开发者可以查看关联的 GitHub 项目、测试资源、提交问题，或贡献工具与示例。高校和企业可以围绕数据集、器件测试与建模、仿真与验证流程、工程试点或战略发展开展合作。请通过<a href="{{ '/zh/contact/' | relative_url }}">联系页面</a>简单介绍你希望解决的问题或合作方向。</p></div></div>
      </div>
    </div>
  </div>
</section>

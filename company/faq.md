---
layout: default
title: FAQ
permalink: /company/faq/
description: Frequently asked questions about AIPE Labs, llms.txt and aipe.md, coding-agent access, open-source resources, engineering use, and collaboration.
---

<header class="hero hero-compact">
  <div class="container">
    <h1>Questions about AIPE Labs</h1>
    <p class="lead">How the open resource index works, what is available today, and how developers, researchers, and companies can take part.</p>
  </div>
</header>

<section class="section">
  <div class="container">
    <div class="faq-list">
      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">What is AIPE Labs?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>AIPE Labs is an open power electronics initiative developed by Spirit Connect. It brings together domain knowledge, engineering tools, specialist agents, datasets, design references, and repeatable workflows so developers and engineers can use them through the coding agents they already work with. The longer-term goal is an AI-assisted engineering platform that can reason across device, converter, and system levels.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">What are llms.txt and aipe.md?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p><a href="{{ '/llms.txt' | relative_url }}"><code>llms.txt</code></a> is the entry point for AI agents: a short public index of what AIPE Labs publishes, organised by engineering task, with how to start each capability and what usually comes next. <a href="{{ '/aipe.md' | relative_url }}"><code>aipe.md</code></a> is the full file, with every capability card in one place. People can read the same index as a page: <a href="{{ '/start/' | relative_url }}">Find a tool by task</a>. Neither file is a model or an application by itself.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">How do I use it with Claude or Codex?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>Paste <strong>https://aipel.co.uk/llms.txt</strong> into a coding agent that can access the web and ask it to read the index before describing your task. For example: “Read this AIPE Labs index, find the relevant capabilities, and help me choose a core material for a 100 kHz transformer.” You do not need an AIPE Labs account or API key to read the public index.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">Is there something to install?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>Reading the index needs no installation. Using a capability usually does: each one is a Python package with its own install command, listed with a self-test under “How to start” on <a href="{{ '/start/' | relative_url }}">Find a tool by task</a>. AIPE Core and AIPE Magnetics Database install from PyPI, and the two databases and AIPE Magnetics Design also provide a local MCP server and a Claude Code plugin. A single plugin that installs and coordinates the whole ecosystem does not exist yet.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">Which AI agents can use AIPE Labs?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>Any coding agent that can retrieve a public URL can use the index. This includes tools such as Claude, Codex, Cursor, and agent frameworks with web access. The exact behaviour depends on the capabilities and permissions of the agent you are using.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">What kinds of engineering work does the ecosystem cover?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>The scope includes power semiconductor devices, electrical and thermal characterisation, lifetime and reliability testing, magnetics, converter simulation and control, finite-element analysis, microgrids, photovoltaic and energy-storage systems, optimisation, sensing, and validation. Coverage varies by topic and continues to grow as new resources are published.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">What is available now, and what is still being built?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>The public index and the capabilities it lists are available now. <a href="{{ '/start/' | relative_url }}">Find a tool by task</a> shows, for each one, its install command and self-test and the date they were last checked. Broader AI-assisted engineering capabilities remain under development, so the website distinguishes published resources from planned capabilities.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">Can AIPE Labs replace engineering review or physical validation?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>No. AIPE Labs is intended to help engineers discover resources, organise analysis, automate repeatable work, and evaluate design options. Outputs should still be checked against original datasheets, models, simulations, applicable standards, and laboratory measurements—especially for safety-critical or production decisions.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">Is AIPE Labs free and open source?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>The index is free to read. The code of the released design-flow repositories is under the MIT licence. Not all data are openly licensed. In the two databases, AIPE’s own data layer is offered under CC BY 4.0, and third-party data keep the terms of their source. Where no licence is named, the database says so for each data set: the semiconductor database publishes manufacturer model data on the repository owner’s own determination, with no permission from the data’s owner recorded, and datasheet values whose makers’ published terms restrict reuse and for which no consent was obtained. The exact statements are the “Data:” lines of its <a href="{{ '/capabilities/aipe.semiconductor-database.md' | relative_url }}">capability card</a> and the <a href="{{ '/database/transistors/' | relative_url }}#rights">device data page</a>. Projects that are still incubating may have other terms, so check each repository. The names AIPE, AIPE Labs and AI for Power Engineering and their logos are not covered by these licences. Commercial engineering work, private pilots, and deeper integrations are discussed separately.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">What happens to confidential information?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>Reading the public AIPE index does not require you to send project data to AIPE Labs. Information you enter into a third-party coding agent is handled under that provider's terms, so do not paste confidential material unless your organisation has approved the workflow. For direct research or industry projects, confidentiality, data handling, deployment, and intellectual-property requirements can be agreed for the specific collaboration.</p></div></div>
      </div>

      <div class="faq-item">
        <button class="faq-q" aria-expanded="false">How can I contribute or collaborate?<span class="faq-icon"></span></button>
        <div class="faq-a"><div class="faq-a-inner"><p>Developers can explore the linked GitHub work, test resources, report issues, or contribute tools and examples. Universities and companies can work with us on datasets, device testing and modelling, simulation and validation workflows, engineering pilots, or strategic development. Use the <a href="{{ '/contact/' | relative_url }}">contact page</a> to introduce the problem or collaboration you have in mind.</p></div></div>
      </div>
    </div>
  </div>
</section>

---
layout: page
title: Portfolio
permalink: /portfolio/
wide: true
description: "Selected work on cloud reliability, capacity, and agentic operations, with the papers, patent, and media coverage behind each project."
---

<div class="portfolio">

<p>Selected work from the last eight years, mostly at Microsoft Azure. Each card opens a page with the problem, the method, the result, and the paper or patent it produced. For the complete publication list, see <a href="https://scholar.google.com/citations?user=M3uIYO4AAAAJ">Google Scholar</a>.</p>

<h2>Cloud platform</h2>

<div class="portfolio-grid">

  <a class="card" href="/research/aegis/">
    <span class="card-figure"><img src="/images/aegis_architecture.png" alt="Aegis architecture: control plane changes correlated with service health signals"></span>
    <span class="card-title">Aegis: change attribution for cloud rollouts</span>
    <span class="card-meta">ICSE SEIP 2023 &middot; US Patent Application 17/900,640 &middot; 2020 to 2026</span>
  </a>

</div>

<h2>Current work at Azure</h2>

<h3 id="capacity">Capacity decision models, 2026</h3>

<p>Azure's capacity planners have to decide which demand to move, which offers to restrict, and which aged quota requests to re-validate before scarce capacity is released. Each of those is a counterfactual question, and each is expensive to get wrong. The team I lead builds the evidence for them: a cross-region demand-shaping recommender that reached a 58-region production pilot in October 2026, an offer-restriction impact model that projects cores and power saved by zone and customer segment, and a reproducible model of backlog age and conversion for re-validation rules.</p>

<h3 id="agentic">Agentic operations and agent evaluation, 2026</h3>

<p>Running a team and running a pipeline both depend on evidence that is usually in someone's head. I designed and built an agent that answers planning and status questions from captured meetings, chats, and mail, behind read-only tools and approval gates, and it now anchors a team agent for the wider organization. On the reliability side, the correlation engine became the team's first agent-operated pipeline: an outside-in monitor, a debug agent, and an onboarding agent surfaced silent failures in 12 of its signal pipelines, typically within a day. Measuring agents is part of the same job: a pipeline scores an incident-response agent's coverage and time to first analysis against engineers, with LLM-as-judge labels on each analysis.</p>

<h2>Statistical methods</h2>

<div class="portfolio-grid">

  <a class="card" href="/research/rare/">
    <span class="card-figure"><img src="/images/rare_tree.png" alt="Tree-structured aggregation of rare binary features"></span>
    <span class="card-title">Rare feature selection in high dimensions</span>
    <span class="card-meta">JASA, 2021</span>
  </a>

  <a class="card" href="/research/hsm/">
    <span class="card-figure"><img src="/images/hsm_algo.jpg" alt="Hierarchical sparse modeling: group lasso and latent overlapping group lasso"></span>
    <span class="card-title">Hierarchical sparse modeling</span>
    <span class="card-meta">Statistical Science, 2017</span>
  </a>

  <a class="card" href="/research/trac/">
    <span class="card-figure"><img src="/images/taxa.png" alt="Tree-guided aggregation of microbial taxa"></span>
    <span class="card-title">Tree-aggregated modeling of microbiome data</span>
    <span class="card-meta">Scientific Reports, 2021</span>
  </a>

  <a class="card" href="/research/lassoarx/">
    <span class="card-figure is-wide"><img src="/images/lasso_arx.png" alt="Online penalty parameter paths for lasso AR-X"></span>
    <span class="card-title">Online penalty selection for lasso AR-X</span>
    <span class="card-meta">arXiv preprint, 2020</span>
  </a>

  <a class="card" href="/research/bar/">
    <span class="card-figure"><img src="/images/BAR_Qt.jpg" alt="Bernoulli autoregressive link prediction on a network"></span>
    <span class="card-title">Bernoulli autoregression for link prediction</span>
    <span class="card-meta">arXiv preprint, 2020</span>
  </a>

</div>

<h2>Public health</h2>

<div class="portfolio-grid">

  <a class="card" href="/research/other/">
    <span class="card-figure"><img src="/images/geo_sids_gam.png" alt="Geographic variation in sudden unexpected infant death in the United States"></span>
    <span class="card-title">Sudden unexpected infant death in the United States</span>
    <span class="card-meta">The Journal of Pediatrics, 2020 &middot; Scientific Reports, 2021 &middot; Microsoft AI for Good</span>
  </a>

</div>

</div>

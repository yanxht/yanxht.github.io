---
layout: page
title: Portfolio
permalink: /portfolio/
wide: true
description: "Selected public work on cloud reliability and high dimensional statistics, with the papers and patent behind each project."
---

<div class="portfolio">

<p>My graduate research was in <em>high dimensional statistics</em>, where the number of variables often exceeded the number of observations. Since joining Microsoft in 2018 I moved into large-scale product analytics, and since 2020 my work has gravitated towards AIOps: using AI to make cloud infrastructure more reliable, resilient, and efficient. The projects below are the ones I can show publicly. Each opens a page with the problem, the method, the result, and the paper or patent it produced. For the complete publication list, see <a href="https://scholar.google.com/citations?user=M3uIYO4AAAAJ">Google Scholar</a>.</p>

<h2>Cloud systems</h2>

<div class="portfolio-grid">

  <a class="card feature" href="/research/aegis/">
    <span class="card-figure"><img src="/images/portfolio/aegis.png" alt="Aegis architecture: control plane changes correlated with service health signals"></span>
    <span class="feature-body">
      <span class="card-title">Aegis: change attribution for cloud rollouts</span>
      <span class="card-meta">ICSE SEIP 2023 &middot; US Patent Application 17/900,640</span>
      <span class="card-desc">A change management system for large-scale cloud. Cross-layer correlation attributes failures to in-flight rollouts, a counterfactual model projects customer impact, and automatic stop decisions catch bad changes before they spread.</span>
      <span class="card-link">Open <span aria-hidden="true">&rarr;</span></span>
    </span>
  </a>

</div>

<h2>Statistical methods</h2>

<div class="portfolio-grid">

  <a class="card" href="/research/rare/">
    <span class="card-figure"><img src="/images/portfolio/rare.png" alt="Tree-structured aggregation of rare binary features"></span>
    <span class="card-title">Rare feature selection in high dimensions</span>
    <span class="card-meta">Journal of the American Statistical Association, 2021</span>
    <span class="card-desc">A shrinkage prior that finds rare binary features, present in few observations but with large effects, without letting them be absorbed by dense noise.</span>
    <span class="card-link">Open <span aria-hidden="true">&rarr;</span></span>
  </a>

  <a class="card" href="/research/hsm/">
    <span class="card-figure"><img src="/images/portfolio/hsm.png" alt="Hierarchical sparse modeling: group lasso and latent overlapping group lasso"></span>
    <span class="card-title">Hierarchical sparse modeling</span>
    <span class="card-meta">Statistical Science, 2017</span>
    <span class="card-desc">Two group lasso formulations for sparsity patterns that follow a tree, with conditions under which each one selects the right structure.</span>
    <span class="card-link">Open <span aria-hidden="true">&rarr;</span></span>
  </a>

  <a class="card" href="/research/trac/">
    <span class="card-figure"><img src="/images/portfolio/trac.png" alt="Tree-guided aggregation of microbial taxa"></span>
    <span class="card-title">Tree-aggregated modeling of microbiome data</span>
    <span class="card-meta">Scientific Reports, 2021</span>
    <span class="card-desc">Phylogenetic trees give structure to compositional microbiome data; the model selects both individual taxa and their aggregates.</span>
    <span class="card-link">Open <span aria-hidden="true">&rarr;</span></span>
  </a>

  <a class="card" href="/research/lassoarx/">
    <span class="card-figure is-panorama"><img src="/images/lasso_arx.png" alt="Timeline of the online penalty parameter selection procedure for lasso AR-X"></span>
    <span class="card-title">Online penalty selection for lasso AR-X</span>
    <span class="card-meta">arXiv preprint, 2020</span>
    <span class="card-desc">An online procedure for choosing the penalty parameter in l1-penalized autoregressive models with exogenous variables.</span>
    <span class="card-link">Open <span aria-hidden="true">&rarr;</span></span>
  </a>

  <a class="card" href="/research/bar/">
    <span class="card-figure"><img src="/images/portfolio/bar.png" alt="Bernoulli autoregressive link prediction on a network"></span>
    <span class="card-title">Bernoulli autoregression for link prediction</span>
    <span class="card-meta">arXiv preprint, 2020</span>
    <span class="card-desc">A Bernoulli autoregressive framework for discovering and predicting links in networks.</span>
    <span class="card-link">Open <span aria-hidden="true">&rarr;</span></span>
  </a>

</div>

<h2>Public health</h2>

<div class="portfolio-grid">

  <a class="card" href="/research/suid-geography/">
    <span class="card-figure"><img src="/images/portfolio/suid-geography.png" alt="Geographic variation in sudden unexpected infant death in the United States"></span>
    <span class="card-title">Geographic variation in sudden unexpected infant death</span>
    <span class="card-meta">The Journal of Pediatrics, 2020</span>
    <span class="card-desc">Where SUID rates vary across the United States, and how much of that variation is explained by known risk factors rather than geography.</span>
    <span class="card-link">Open <span aria-hidden="true">&rarr;</span></span>
  </a>

  <a class="card" href="/research/suid-altitude/">
    <span class="card-figure"><img src="/images/portfolio/suid-altitude.png" alt="Altitude and risk of sudden unexpected infant death in the United States"></span>
    <span class="card-title">Altitude and risk of sudden unexpected infant death</span>
    <span class="card-meta">Scientific Reports, 2021</span>
    <span class="card-desc">A small but statistically significant increase in SUID risk for births above 8,000 feet, estimated from six years of national linked birth and death records.</span>
    <span class="card-link">Open <span aria-hidden="true">&rarr;</span></span>
  </a>

</div>

</div>

---
layout: page
title: Research
permalink: /research/
description: "Work on capacity decision models, agentic operations, and cloud reliability, with the papers and patent behind each project."
---

Most of my work starts from a measurement problem. A cloud has to decide which capacity to move, which rollout to stop, and now which agent to trust, and each of those decisions needs evidence that survives scrutiny. Below are the projects, each with the paper or patent it produced.

## Cloud systems and reliability

<div class="entry">
  <div class="entry-title"><a href="/research/aegis/">Aegis: attributing change impact across layers</a></div>
  <div class="entry-meta">ICSE SEIP 2023 &middot; US Patent Application 17/900,640 &middot; <a href="https://dl.acm.org/doi/abs/10.1109/ICSE-SEIP58684.2023.00026">paper</a> &middot; <a href="https://www.freepatentsonline.com/20240069999.pdf">patent application</a></div>
  <p>A change management system for large-scale cloud: cross-layer correlation attributes failures to in-flight rollouts, a counterfactual model projects customer impact, and automatic stop decisions catch bad changes before they spread. As charter lead I grew coverage to 24 components; the engine stopped 192 deployments at 77 to 92 percent quarterly precision.</p>
</div>

<div class="entry">
  <div class="entry-title">Capacity decision models</div>
  <div class="entry-meta">Applied work at Azure, 2026</div>
  <p>Models that let capacity planners compare options before acting: a demand-shaping recommender, projected cores and power saved by restricting an offer, and evidence for which aged quota requests to re-validate before releasing scarce capacity.</p>
</div>

<div class="entry">
  <div class="entry-title">Agentic operations and agent evaluation</div>
  <div class="entry-meta">Applied work at Azure, 2026</div>
  <p>Agents that run team planning and status on cited evidence behind read-only tools and approval gates, and agents that operate and debug production detection pipelines. Measuring them is part of the work: coverage, time to first analysis, and LLM-as-judge labels per analysis.</p>
</div>

## Statistics and methods

<div class="entry">
  <div class="entry-title"><a href="/research/rare/">Rare feature selection in high dimensions</a></div>
  <div class="entry-meta">Journal of the American Statistical Association, 2021 &middot; <a href="https://www.tandfonline.com/doi/abs/10.1080/01621459.2020.1796677">paper</a> &middot; <a href="https://arxiv.org/abs/1803.06675">arXiv</a></div>
  <p>A shrinkage prior that finds rare binary features, those present in few observations but with large effects, without letting them be absorbed by dense noise.</p>
</div>

<div class="entry">
  <div class="entry-title"><a href="/research/hsm/">Hierarchical sparse modeling</a></div>
  <div class="entry-meta">Statistical Science, 2017 &middot; <a href="https://arxiv.org/abs/1512.01631">arXiv</a></div>
  <p>Two group lasso formulations for sparsity patterns that follow a tree, with conditions under which each one selects the right structure.</p>
</div>

<div class="entry">
  <div class="entry-title"><a href="/research/trac/">Tree-aggregated predictive modeling of microbiome data</a></div>
  <div class="entry-meta">Scientific Reports, 2021 &middot; <a href="https://www.nature.com/articles/s41598-021-93645-3">paper</a> &middot; <a href="https://www.biorxiv.org/content/10.1101/2020.09.01.277632v1">bioRxiv</a></div>
  <p>Phylogenetic trees give structure to compositional microbiome data; the model selects both individual taxa and their aggregates.</p>
</div>

<div class="entry">
  <div class="entry-title"><a href="/research/lassoarx/">Online penalty selection for lasso AR-X</a></div>
  <div class="entry-meta">arXiv preprint, 2020 &middot; <a href="http://arxiv.org/abs/2010.07594">arXiv</a></div>
  <p>An online procedure for choosing the penalty parameter in l1-penalized autoregressive models with exogenous variables.</p>
</div>

<div class="entry">
  <div class="entry-title"><a href="/research/bar/">Bernoulli autoregression for link prediction</a></div>
  <div class="entry-meta">arXiv preprint, 2020 &middot; <a href="https://arxiv.org/abs/2007.11811">arXiv</a></div>
  <p>A Bernoulli autoregressive framework for discovering and predicting links in networks.</p>
</div>

## Public health

<div class="entry">
  <div class="entry-title"><a href="/research/other/">Sudden unexpected infant death in the United States</a></div>
  <div class="entry-meta">The Journal of Pediatrics, 2020 &middot; Scientific Reports, 2021 &middot; <a href="https://www.sciencedirect.com/science/article/pii/S002234762030010X">paper</a> &middot; <a href="https://www.nature.com/articles/s41598-021-81613-w">paper</a></div>
  <p>Volunteer work with Microsoft AI for Good on geographic variation in sudden unexpected infant death.</p>
</div>

<p>For the complete list, see <a href="https://scholar.google.com/citations?user=M3uIYO4AAAAJ">Google Scholar</a>.</p>

> I have learned a lot in my life. Unfortunately, most of it is about technicalities.
> -- <cite>Y.R.</cite>

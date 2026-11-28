---
layout: page
title: Research
permalink: /research/
description: "Current work on capacity decision models, agentic operations, and AIOps reliability, plus earlier research in high dimensional statistics."
---

{% comment %}
{% include image_caption.html url="/images/comic_causal.png" caption="Comic from xkcd.com" width_perc=35 align="right" %}
{% endcomment %}

> I have learned a lot in my life. Unfortunately, most of it is about technicalities.
> -- <cite>Y.R.</cite>

My graduate research was in *high dimensional statistics*, where the number of variables often exceeded observations. At Microsoft I moved into large-scale product analytics, then into cloud reliability, and the same question keeps coming back: how do you make a decision you can defend when the data is noisy, the system is huge, and the cost of being wrong is real. 

## Current work

- **Capacity decision models.** Demand shaping, offer restriction impact, and quota backlog:
  models that let planners compare options before they move capacity or restrict an offer.
- **Agentic operations.** Agents that run team planning and status on cited evidence behind
  read-only tools and approval gates, and agents that operate and debug production detection
  pipelines.
- **Agent evaluation.** Measuring what an agent actually takes off an engineer's plate, with
  coverage, time to first analysis, and LLM-as-judge labels.

## Earlier work

- [Aegis: Attributing Change Impact in Cloud Systems](https://yanxht.github.io/research/aegis/),
  a change management system for large-scale cloud: cross-layer change attribution, a
  counterfactual impact model, and automatic stop decisions before bad rollouts spread.
- [Rare Feature Selection in High Dimensions](https://yanxht.github.io/research/rare/)
- [Tree-Aggregation of Compositional Data](https://yanxht.github.io/research/trac/)
- [Hierarchical Sparse Modeling](https://yanxht.github.io/research/hsm/)
- [Online Updating Lasso AR-X](https://yanxht.github.io/research/lassoarx/)
- [Bernoulli Auto Regressive Framework for Link Prediction](https://yanxht.github.io/research/bar/)
- [SUID Studies](https://yanxht.github.io/research/other/)

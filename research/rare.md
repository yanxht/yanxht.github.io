---
layout: page
title: Rare Feature Selection in High Dimensions
permalink: /research/rare/
parent: "Portfolio"
parent_url: /portfolio/
links:
  - { href: "https://www.tandfonline.com/doi/abs/10.1080/01621459.2020.1796677", label: "Rare Feature Selection in High Dimensions", note: "Journal of the American Statistical Association, 2021" }
  - { href: "https://arxiv.org/abs/1803.06675", label: "arXiv preprint" }
  - { href: "https://cran.r-project.org/web/packages/rare/index.html", label: "R package: rare", note: "CRAN" }
---

<p class="entry-meta">Journal of the American Statistical Association, 2021 &middot; <a href="https://www.tandfonline.com/doi/abs/10.1080/01621459.2020.1796677">paper</a> &middot; <a href="https://arxiv.org/abs/1803.06675">arXiv</a></p>

It is common in modern prediction problems for many predictor variables to be counts of rarely occurring events. This leads to design matrices in which many columns are highly sparse. The challenge posed by such "rare features" has received little attention despite its prevalence in diverse areas, ranging from natural language processing (e.g., rare words) to biology (e.g., rare species). We show, both theoretically and empirically, that not explicitly accounting for the rareness of features can greatly reduce the effectiveness of an analysis. We next propose a framework for aggregating rare features into denser features in a flexible manner that creates better predictors of the response. Our strategy leverages side information in the form of a tree that encodes feature similarity.

We apply our method to data from TripAdvisor, in which we predict the numerical rating of a hotel based on the text of the associated review.  Our method achieves high accuracy by making effective use of rare words; by contrast, the lasso is unable to identify highly predictive words if they are too rare.  A companion R package, called *rare*, implements our new estimator, using the alternating direction method of multipliers.

{% include image_nocaption.html url="/images/rare_tree.png" width_perc=80 align="center" caption="Tree-structured aggregation of rare binary features" %}

{% include project-footer.html %}
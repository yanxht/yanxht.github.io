---
layout: page
title: Attributing Change Impact in Cloud Systems with Aegis
permalink: /research/aegis/
parent: "Portfolio"
parent_url: /portfolio/
links:
  - { href: "https://dl.acm.org/doi/abs/10.1109/ICSE-SEIP58684.2023.00026", label: "Aegis: Attribution of Control Plane Change Impact across Layers and Components for Cloud Systems", note: "ICSE SEIP 2023" }
  - { href: "https://www.freepatentsonline.com/20240069999.pdf", label: "Detecting and Mitigating Cross-Layer Impact of Change Events on a Cloud Computing System", note: "US Patent Application 17/900,640, 2024" }
  - { href: "https://www.msra.cn/zh-cn/news/features/icse-2023", label: "Media coverage of Aegis", note: "Microsoft Research Asia" }
---

<p class="entry-meta">ICSE SEIP 2023 &middot; US Patent Application 17/900,640 &middot; <a href="https://dl.acm.org/doi/abs/10.1109/ICSE-SEIP58684.2023.00026">paper</a> &middot; <a href="https://www.freepatentsonline.com/20240069999.pdf">patent application</a></p>

{% include image_nocaption.html url="/images/aegis_architecture.png" width_perc=100 align="center" caption="Aegis architecture: control plane changes correlated with service health signals" %}

Modern cloud control plane infrastructure like Microsoft Azure has evolved into a complex one to serve customer needs for diverse types of services and adequate cloud-based resources. On such interconnected system, implementing changes at one component can have an impact on other components, even across different hierarchical computing layers. As a result of the complexity and interconnected nature of the cloud-based services, it poses a challenge to correctly attribute service quality degradation to a control plane change, to infer causality between the two and to mitigate any negative impact. 

In this paper, we present Aegis, an end-to-end analytical service for attributing control plane change impact across computing layers and service components in large-scale real-world cloud systems. Aegis processes and correlates service health signals and control plane changes across components to construct the most probable causal relationship. Aegis at its core leverages a domain knowledge driven correlation algorithm to attribute platform signals to changes, and a counterfactual projection model to quantify control plane change impact to customers. Aegis can mitigate the impact of bad changes by alerting service team and recommending pausing the bad ones. 

Since Aegis’ inception in Azure Control Plane, it has caught several bad changes across service components and layers, and promptly paused them to guard the quality of service. Aegis achieves precision and recall around 80% on real-world control plane deployments.

Here is a [media coverage](https://www.msra.cn/zh-cn/news/features/icse-2023) of Aegis with screenshot pasted below.

{% include image_nocaption.html url="/images/aegis_msra_blog.png" width_perc=80 align="center" caption="Media coverage of Aegis from Microsoft Research Asia" %}

Along with the paper, we published a [patent](https://www.freepatentsonline.com/y2024/0069999.html) with USPTO in February 2024:

{% include image_nocaption.html url="/images/aegis_patent.jpg" width_perc=80 align="center" caption="Patent application cover page" %}

{% include project-footer.html %}


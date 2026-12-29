---
layout: page
title: Research
permalink: /projects/
description: Research projects on physics-informed machine learning, origami metamaterials, and scientific computing.
nav: true
nav_order: 1
display_categories: [Origami Metamaterials, AI for Science and Engineering]
---

<style>
  .projects h2.category { color: var(--global-text-color) !important; text-align: left !important; font-size: 1.5rem; border-bottom: 1px solid var(--global-divider-color); margin-top: 2rem; margin-bottom: 0; padding-bottom: 0.4rem; }
  .proj-row { display: grid; grid-template-columns: 240px 1fr; gap: 1.2rem; align-items: start; padding: 1.1rem 0; border-bottom: 1px solid var(--global-divider-color); }
  .proj-thumb { display: block; width: 100%; aspect-ratio: 16 / 10; object-fit: contain; background: #fff; border: 1px solid var(--global-divider-color); border-radius: 4px; }
  .proj-text h3 { margin: 0 0 0.35rem; font-size: 1.1rem; line-height: 1.3; }
  .proj-text p { margin: 0; font-size: 0.93rem; }
  .proj-thumb-empty { display: flex; align-items: center; justify-content: center; font-size: 0.85rem; color: var(--global-text-color-light); }
  @media (max-width: 640px) {
    .proj-row { grid-template-columns: 1fr; }
    .proj-media:has(> .proj-thumb-empty) { display: none; }
  }
</style>

<div class="projects">
{%- assign headings = page.display_categories | join: "|" | append: "|Other Projects" | split: "|" %}
{%- for category in headings %}
<h2 class="category">{{ category }}</h2>
{%- if category == "Other Projects" %}
{%- assign sorted_projects = site.projects | sort: "importance" %}
{%- else %}
{%- assign sorted_projects = site.projects | where: "category", category | sort: "importance" %}
{%- endif %}
{%- for project in sorted_projects %}
{%- if category == "Other Projects" and page.display_categories contains project.category %}{% continue %}{% endif %}
<div class="proj-row">
<div class="proj-media">
{%- if project.video %}
<a href="{{ project.url | relative_url }}"><video class="proj-thumb" src="{{ project.video | relative_url }}" autoplay loop muted playsinline preload="metadata"></video></a>
{%- elsif project.img %}
<a href="{{ project.url | relative_url }}"><img class="proj-thumb" src="{{ project.img | relative_url }}" alt="{{ project.title | escape }}" loading="lazy"></a>
{%- else %}
<div class="proj-thumb proj-thumb-empty">Figure coming soon</div>
{%- endif %}
</div>
<div class="proj-text">
<h3><a href="{{ project.url | relative_url }}">{{ project.title }}</a></h3>
<p>{{ project.description }}</p>
</div>
</div>
{%- endfor %}
{%- endfor %}
</div>

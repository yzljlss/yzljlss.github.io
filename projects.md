---
layout: default
title: 项目
permalink: /projects/
description: 做过的一些东西。
published: false
---

<header class="page-head">
  <h1>项目</h1>
  <p>这里记录我参与或独立完成的项目。</p>
</header>

<div class="card-grid projects-grid">
  {% for project in site.data.projects %}
    <article class="card">
      <h3>{% if project.url %}<a href="{{ project.url }}">{{ project.name }}</a>{% else %}{{ project.name }}{% endif %}</h3>
      <p>{{ project.description }}</p>
      {% if project.tags %}<p class="tags">{% for tag in project.tags %}<span>{{ tag }}</span>{% endfor %}</p>{% endif %}
    </article>
  {% endfor %}
</div>

> 提示：项目列表由 [`_data/projects.yml`](_data/projects.yml) 驱动，按同样的格式追加条目即可。

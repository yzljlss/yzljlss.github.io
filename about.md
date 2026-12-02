---
layout: default
title: 关于
permalink: /about/
description: 关于我和这个站点。
---

## 关于我

我是 **{{ site.author.name }}**。这里是我用来沉淀技术笔记、记录项目进展和分享思考的地方。

如果你正在寻找某种解决方案，或者只是想看看我最近在折腾什么，希望这些内容对你有帮助。

## 这个站点

- 由 **Jekyll** 生成，托管在 **GitHub Pages**
- 源码开放，提交到 `main` 分支后会自动重新构建
- 支持 RSS 订阅：{% assign rss = '/feed.xml' | relative_url %}[feed.xml]({{ rss }})

## 联系我

{% assign has_link = false %}
{% for link in site.author.links %}
  - [{{ link.title }}]({{ link.url }})
  {% assign has_link = true %}
{% endfor %}

{% unless has_link %}
  暂时没有公开链接，后续会补充。
{% endunless %}

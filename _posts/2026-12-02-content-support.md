---
layout: post
title: 站点内容能力升级：Mermaid、公式、代码块与图片
date: 2026-12-02 15:30:00 +0800
description: 记录站点新增的四种内容能力：流程图渲染、数学公式、语法高亮代码块与图片/图注。
category: 站点
tags: [Jekyll, Mermaid, KaTeX, 工具链]
---

这篇短文同时验证站点刚加入的四种内容能力。如果你能看到下面的流程图、公式和带颜色标签的代码块，说明升级已经生效。

## 1. Mermaid 流程图

直接写 `mermaid` 围栏代码块即可，不需要额外 Front Matter：

```mermaid
flowchart LR
  A[WorkBuddy 生成 md] --> B{格式适配}
  B --> C[写入 _posts]
  C --> D[git push main]
  D --> E[GitHub Pages 构建]
  E --> F[公开访问]
```

## 2. 数学公式

行内公式用 `$...$`，例如质能方程 $E = mc^2$，高斯积分 $\int_{-\infty}^{\infty} e^{-x^2}dx = \sqrt{\pi}$。

块级公式用 `$$...$$`：

$$
\nabla \cdot \mathbf{E} = \frac{\rho}{\varepsilon_0}
$$

$$
\Pr(A \mid B) = \frac{\Pr(B \mid A)\Pr(A)}{\Pr(B)}
$$

## 3. 代码块与语法高亮

Python：

```python
def greet(name: str) -> str:
    """返回一句问候。"""
    return f"Hello, {name}!"
```

JavaScript：

```js
const greet = (name) => `Hello, ${name}!`;
console.log(greet("yzljlss"));
```

Shell：

```bash
git add -A && git commit -m "update" && git push origin main
```

代码块右上角有「复制」按钮，语言由围栏后的标识决定。

## 4. 图片与图注

普通图片：

![示例架构图](/assets/images/sample-diagram.svg)

带图注的写法（使用 HTML `figure`）：

<figure>
  <img src="/assets/images/sample-diagram.svg" alt="示例架构图">
  <figcaption>图 1：从 Markdown 到公开站点的发布链路</figcaption>
</figure>

图片放在 `assets/images/` 下，用根路径引用即可；`figure` 写法会给图片加上居中排版和图注样式。

## 小结

| 能力 | 写法 | 渲染依赖 |
| --- | --- | --- |
| 流程图 | mermaid 围栏代码块 | Mermaid.js |
| 公式 | 行内 `$...$`、块级 `$$...$$` | KaTeX |
| 代码块 | 带语言标识的围栏代码块 | Rouge + 本地 CSS |
| 图片 | `![alt](/assets/images/x.svg)` 与 figure 图注 | 本地图片 + 样式 |

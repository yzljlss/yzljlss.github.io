# yzljlss.github.io

使用 **Jekyll** 搭建的个人站点，部署目标为 GitHub Pages：`https://yzljlss.github.io`。

## 目录说明

| 路径 | 作用 |
| --- | --- |
| `_config.yml` | 站点标题、描述、作者信息、URL、插件等全局配置 |
| `_data/projects.yml` | 项目列表数据源，按相同格式追加即可 |
| `_includes/` | 页头、页脚、HTML head 等公共片段 |
| `_layouts/` | 默认布局与文章布局 |
| `_posts/` | 博客文章，文件名格式 `YYYY-MM-DD-标题.md` |
| `_tag_pages/` | 标签归档页（由同步脚本生成，输出至 `/tags/<slug>/`） |
| `_category_pages/` | 分类归档页（由同步脚本生成，输出至 `/categories/<slug>/`） |
| `_data/taxonomy.yml` | 标签/分类显示名 → URL slug 的映射 |
| `scripts/sync_taxonomy.py` | 从文章 Front Matter 同步标签/分类页面与映射 |
| `index.html` | 首页（两栏：文章列表 + 分类/标签侧栏） |
| `blog/index.html` | 博客列表页（`/blog/`），分页模板，不能设 `permalink` |
| `tags.html` | 标签云（`/tags/`） |
| `categories.html` | 分类列表（`/categories/`） |
| `about.md` | 关于页（`/about/`） |
| `projects.md` | 项目页源码，已设 `published: false` 且被 `_config.yml` 的 `exclude` 排除，当前不生成页面；恢复时移除这两处设置即可 |
| `assets/css/style.css` | 样式，支持浅色 / 深色模式 |
| `assets/favicon.svg` | 站点图标 |

## 发布到 GitHub Pages

1. 在 GitHub 创建仓库 **`yzljlss/yzljlss.github.io`**（若已存在可跳过）。
2. 把本目录所有文件提交到该仓库的 `main` 分支。
3. 进入仓库 **Settings → Pages**，将 Source 设为 **Deploy from a branch**，分支选 `main`、目录选 `/ (root)`，保存。
4. 等待自动构建完成，访问 <https://yzljlss.github.io>。

后续每次向 `main` 推送提交，GitHub Pages 都会自动重新构建站点。

## 本地预览（可选）

需要本机安装 Ruby（建议 3.1+）与 Bundler：

```bash
bundle install
bundle exec jekyll serve
```

然后访问 <http://localhost:4000>。

> 当前生成环境未安装 Ruby / Bundler，因此未能在此处执行本地构建；站点源码本身不依赖远程主题，GitHub Pages 可直接使用自带环境构建。

## 自定义

- 修改 `_config.yml` 中的 `title`、`description`、`author`，以及 `author.links` 里的社交 / 联系链接。
- 修改 `_data/projects.yml` 中的项目条目。
- 新建文章：在 `_posts/` 下创建 `YYYY-MM-DD-标题.md`，参考已有示例填写 Front Matter。可加 `category: 分类名` 和 `tags: [标签1, 标签2]`。
- 写完文章后运行 `python scripts/sync_taxonomy.py`，自动为新增标签/分类建立归档页并更新映射；脚本不会覆盖已有页面的手工修改。
- 若邮箱可用，把 `_config.yml` 中的 `author.email` 填成真实地址，并在 `about.md` 中追加一个链接项。

## 内容能力

- **Mermaid**：用 `mermaid` 围栏代码块，脚本按需加载，主题随系统明暗切换。
- **数学公式**：行内 `$...$`、块级 `$$...$$`，KaTeX 按需加载。
- **代码块**：带语言标识的围栏代码块自动语法高亮，右上角有复制按钮。
- **图片**：放 `assets/images/`，用 `![alt](/assets/images/x.svg)` 引用；`figure` + `figcaption` 可加图注。
- **标签/分类**：纯 Liquid 实现，不依赖 GitHub Pages 白名单之外的插件。新增标签后必须跑同步脚本，否则归档页 404。
- **文章翻页**：`jekyll-paginate`（GitHub Pages 白名单插件），首页侧栏展示分类与标签。分页模板是 `blog/index.html`，每页篇数由 `_config.yml` 的 `paginate` 控制（当前为 5），翻页地址 `/blog/page2/`、`/blog/page3/` 等。文章数未超过每页篇数时不显示翻页控件。

## 项目页隐藏说明

项目相关文件（`projects.md`、`_data/projects.yml`）均保留，只是临时隐藏：

- `_config.yml` 的 `exclude` 中含 `projects.md` → 不生成 `/projects/`（返回 404）
- `projects.md` Front Matter 含 `published: false` → 即使从 `exclude` 移除也不会输出
- 顶部导航与首页均已移除项目入口

恢复时删除 `exclude` 中的 `projects.md` 和 Front Matter 中的 `published: false`，再在 `_includes/header.html` 加回导航链接即可。

## 设计红线

- `date` 必须早于当前 UTC，否则 Jekyll 会丢弃该文章（发布后 404）。
- 不要往 `_config.yml` 的 `plugins` 里加非白名单插件（如 `jekyll-archives`、`jekyll-paginate-v2`），branch 部署模式不支持；`jekyll-paginate` 是白名单内的，可用。
- `blog/index.html` 不能加 `permalink`，否则 `jekyll-paginate` 会失效（Jekyll 官方文档明确要求）。
- 标签/分类的中文显示名与 URL slug 的对应关系只维护在 `_data/taxonomy.yml`，不要直接改归档页文件名。
- 统计脚本（若日后引入）必须异步加载，不能阻塞首屏。

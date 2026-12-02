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
| `index.html` | 首页 |
| `blog.html` | 博客列表页（`/blog/`） |
| `about.md` | 关于页（`/about/`） |
| `projects.md` | 项目页（`/projects/`） |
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
- 新建文章：在 `_posts/` 下创建 `YYYY-MM-DD-标题.md`，参考已有示例填写 Front Matter。
- 若邮箱可用，把 `_config.yml` 中的 `author.email` 填成真实地址，并在 `about.md` 中追加一个链接项。

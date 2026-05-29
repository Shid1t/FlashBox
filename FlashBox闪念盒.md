# FlashBox 闪念盒 - 需求文档

这是一个软件开发的需求文档，请你保存到本地，.md格式，名字叫做FlashBox闪念盒.md，你现在是一个资深全栈工程师，请帮我从 0 开发一个"三端灵感记录应用"的 MVP 版本。

这个项目的核心不是复杂笔记软件，而是一个极简的"灵感收集箱"。用户可以在 Web、桌面端、手机端快速记录想法、链接、截图和图片，并以卡片瀑布流的形式查看和整理。

请你严格按照下面需求开发，不要随意扩展复杂功能。优先保证项目能运行、结构清晰、代码可维护。

# 一、项目目标

开发一个支持 Web + 桌面端 + 手机端响应式访问的灵感记录应用。

用户可以：

1. 快速记录一段文字想法。
2. 粘贴一个链接并保存为链接卡片。
3. 上传图片或截图并保存为图片卡片。
4. 在首页以瀑布流卡片形式查看所有记录。
5. 对卡片进行分类、打标签、收藏、归档、搜索、编辑、删除。
6. 桌面端使用 Tauri 包装 Web 应用。
7. 手机端先使用响应式 Web / PWA，不做原生 App。

# 二、技术栈要求

如果当前目录是空项目，请按照以下技术栈创建项目：

## 前端

* Vue 3
* TypeScript
* Vite
* Pinia
* Vue Router
* Tailwind CSS
* Axios
* 瀑布流布局组件可自行选择，也可以用 CSS columns / masonry 实现
* PWA 支持

## 桌面端

* Tauri
* 复用 Web 前端
* 支持桌面端窗口运行
* 后续预留快捷键唤起功能，但第一版可以先不实现全局快捷键

## 后端

优先使用：

* FastAPI
* SQLAlchemy
* PostgreSQL
* Alembic
* JWT 登录鉴权
* 文件上传支持本地存储

如果你判断当前环境更适合 Node.js，也可以使用 NestJS / Express，但请保持接口设计一致。

## 数据库

* PostgreSQL
* 开发环境可以提供 Docker Compose 启动 PostgreSQL

# 三、MVP 功能范围

请先完成 MVP，不要做 AI 功能，不要做多人协作，不要做复杂富文本编辑器。

必须实现：

1. 用户注册
2. 用户登录
3. JWT 鉴权
4. 创建卡片
5. 卡片列表
6. 卡片详情
7. 编辑卡片
8. 删除卡片
9. 收藏卡片
10. 归档卡片
11. 分类管理
12. 标签管理
13. 给卡片设置分类和标签
14. 上传图片
15. 粘贴链接保存
16. 简单链接解析
17. 搜索卡片
18. 首页瀑布流展示
19. 响应式布局
20. Tauri 桌面端基础包装
21. PWA 基础配置

# 四、页面要求

## 1. 登录页

路径：

* /login
* /register

功能：

* 用户注册
* 用户登录
* 登录成功后保存 token
* 自动跳转到首页

## 2. 首页

路径：

* /

首页是最重要的页面。

页面顶部必须有一个非常明显的快速输入区域。

快速输入区域支持：

* 输入文字
* 粘贴链接
* 上传图片
* 保存按钮

交互要求：

* 打开首页后输入框自动聚焦
* 用户输入文字后，点击保存，生成 idea 类型卡片
* 用户输入 URL 后，生成 link 类型卡片
* 用户上传图片后，生成 image 类型卡片
* 保存成功后清空输入框
* 新卡片显示在瀑布流最前面

首页还需要有：

* 分类筛选
* 标签筛选
* 搜索框
* 收藏筛选
* 归档筛选
* 卡片瀑布流区域

## 3. 卡片详情页

路径：

* /cards/:id

功能：

* 查看完整内容
* 编辑标题
* 编辑正文
* 修改分类
* 修改标签
* 查看原始链接
* 查看图片
* 收藏 / 取消收藏
* 归档 / 取消归档
* 删除卡片

## 4. 分类管理页

路径：

* /categories

功能：

* 查看分类列表
* 创建分类
* 编辑分类
* 删除分类

## 5. 标签管理页

路径：

* /tags

功能：

* 查看标签列表
* 创建标签
* 删除标签

## 6. 设置页

路径：

* /settings

第一版只需要实现：

* 显示当前用户信息
* 退出登录
* 显示数据统计，例如卡片数量、分类数量、标签数量

# 五、卡片类型

卡片表中的 type 字段支持：

* idea：普通想法卡片
* link：链接卡片
* image：图片卡片
* video：视频链接卡片，可通过 YouTube、抖音、Bilibili 链接简单识别
* mixed：混合卡片，第一版可以预留，不需要复杂实现

# 六、数据库设计

请创建以下数据表。

## users

字段：

* id
* email
* password_hash
* nickname
* avatar_url
* created_at
* updated_at

## cards

字段：

* id
* user_id
* type
* title
* content
* summary
* category_id
* is_favorite
* is_archived
* source_url
* source_platform
* cover_image_url
* metadata
* created_at
* updated_at
* deleted_at

说明：

* metadata 使用 JSON / JSONB
* deleted_at 用于软删除
* 卡片默认按照 created_at 倒序排列

## categories

字段：

* id
* user_id
* name
* description
* sort_order
* created_at
* updated_at

## tags

字段：

* id
* user_id
* name
* created_at
* updated_at

## card_tags

字段：

* id
* card_id
* tag_id
* created_at

## attachments

字段：

* id
* card_id
* file_type
* file_url
* thumbnail_url
* original_filename
* file_size
* width
* height
* created_at

## link_previews

字段：

* id
* card_id
* url
* title
* description
* image_url
* site_name
* favicon_url
* platform
* raw_html
* created_at
* updated_at

# 七、后端 API 要求

请实现 REST API。

## Auth

* POST /api/auth/register
* POST /api/auth/login
* POST /api/auth/logout
* GET /api/auth/me

## Cards

* GET /api/cards
* POST /api/cards
* GET /api/cards/:id
* PUT /api/cards/:id
* DELETE /api/cards/:id
* POST /api/cards/:id/favorite
* POST /api/cards/:id/archive

GET /api/cards 支持查询参数：

* keyword
* category_id
* tag_id
* type
* is_favorite
* is_archived
* page
* page_size

## Categories

* GET /api/categories
* POST /api/categories
* PUT /api/categories/:id
* DELETE /api/categories/:id

## Tags

* GET /api/tags
* POST /api/tags
* DELETE /api/tags/:id

## Uploads

* POST /api/uploads
* DELETE /api/uploads/:id

## Link Preview

* POST /api/link-preview

请求：

```json
{
  "url": "https://www.youtube.com/watch?v=xxxx"
}
```

返回：

```json
{
  "title": "页面标题",
  "description": "页面描述",
  "image_url": "封面图地址",
  "site_name": "YouTube",
  "platform": "youtube"
}
```

链接解析失败时，不要阻止保存卡片，只保存原始 URL。

# 八、前端组件要求

请至少拆分以下组件：

* QuickCapture.vue：快速记录输入区
* CardGrid.vue：瀑布流卡片列表
* IdeaCard.vue：单个卡片
* CardDetail.vue：卡片详情
* CategorySelector.vue：分类选择
* TagSelector.vue：标签选择
* SearchBar.vue：搜索框
* UploadButton.vue：上传按钮
* AppLayout.vue：整体布局
* Sidebar.vue：侧边栏
* MobileNav.vue：手机端底部导航

# 九、UI 风格要求

整体风格：

* 极简
* 干净
* 卡片化
* 有呼吸感
* 支持浅色和深色模式
* 不要过度复杂

设计参考：

* Pinterest 瀑布流
* Notion 简洁感
* Apple Notes 轻量感
* Raycast 快速输入体验

首页布局：

* 左侧可以有侧边栏
* 中间是主内容区
* 顶部是快速记录区域
* 下方是瀑布流卡片

手机端：

* 顶部保留快速输入
* 底部导航包括：首页、分类、收藏、设置
* 卡片改为单列或双列

# 十、桌面端要求

使用 Tauri 包装前端。

第一版实现：

* 可以启动桌面窗口
* 可以登录
* 可以记录卡片
* 可以查看卡片
* 可以上传图片
* 可以和 Web 端共用同一个后端 API

后续预留：

* 系统托盘
* 全局快捷键
* 剪贴板监听
* 快速悬浮输入框

但第一版不要强行实现这些高级功能。

# 十一、PWA 要求

请配置基础 PWA：

* manifest
* app name
* icon 占位
* theme color
* 可安装到手机桌面
* 基础 service worker

第一版不要求复杂离线同步。

# 十二、开发方式要求

请按照以下顺序执行：

1. 先检查当前目录结构。
2. 如果是空目录，创建完整项目结构。
3. 先搭建后端基础项目。
4. 实现数据库模型和迁移。
5. 实现登录注册。
6. 实现卡片 CRUD。
7. 实现分类和标签。
8. 实现上传。
9. 实现链接解析。
10. 搭建前端项目。
11. 实现登录注册页面。
12. 实现首页快速记录。
13. 实现瀑布流卡片列表。
14. 实现卡片详情页。
15. 实现分类和标签管理页。
16. 实现搜索和筛选。
17. 加入响应式布局。
18. 加入 PWA。
19. 加入 Tauri。
20. 最后补充 README 和启动文档。

不要一开始就写很多无关功能。

# 十三、代码质量要求

请遵守：

1. 使用 TypeScript，不要使用 any，除非确实必要。
2. 后端需要有清晰的 service / schema / model / route 分层。
3. 前端需要有清晰的 api / store / components / pages 分层。
4. 接口错误要有统一处理。
5. 登录 token 要统一管理。
6. API 地址需要通过环境变量配置。
7. 上传文件大小需要限制。
8. 用户只能访问自己的数据。
9. 删除卡片默认软删除。
10. README 必须写清楚启动方式。

# 十四、项目目录建议

请尽量使用下面目录结构：

```text
idea-box/
  backend/
    app/
      main.py
      core/
      models/
      schemas/
      api/
      services/
      utils/
    alembic/
    requirements.txt
    .env.example

  frontend/
    src/
      api/
      assets/
      components/
      layouts/
      pages/
      router/
      stores/
      types/
      utils/
    index.html
    package.json
    vite.config.ts
    tailwind.config.js

  desktop/
    src-tauri/

  docker-compose.yml
  README.md
```

如果 Tauri 需要和 frontend 放在一起，也可以根据最佳实践调整，但请在 README 中说明。

# 十五、验收标准

开发完成后，请确保满足：

1. docker-compose 可以启动 PostgreSQL。
2. 后端可以正常启动。
3. 前端可以正常启动。
4. 用户可以注册登录。
5. 用户可以创建文本卡片。
6. 用户可以粘贴链接生成链接卡片。
7. 用户可以上传图片生成图片卡片。
8. 首页可以显示瀑布流卡片。
9. 可以搜索卡片。
10. 可以按分类筛选。
11. 可以按标签筛选。
12. 可以收藏卡片。
13. 可以归档卡片。
14. 可以编辑卡片。
15. 可以删除卡片。
16. 手机端布局可用。
17. Tauri 桌面端可以启动。
18. README 中有完整启动命令。

# 十六、输出要求

请你边开发边说明你做了什么。

每完成一个阶段，请给出：

1. 修改了哪些文件
2. 实现了什么功能
3. 如何运行或测试
4. 是否还有未完成项

最后请输出：

1. 项目结构说明
2. 后端启动命令
3. 前端启动命令
4. 桌面端启动命令
5. 数据库迁移命令
6. 测试账号创建方式
7. 已完成功能列表
8. 未完成功能列表
9. 下一步建议

# 十七、重要限制

不要做以下事情：

1. 不要一上来做 AI 功能。
2. 不要做多人协作。
3. 不要做复杂富文本编辑器。
4. 不要做复杂权限系统。
5. 不要做原生 iOS / Android。
6. 不要做社交分享。
7. 不要把项目做成 Notion。
8. 不要忽略桌面端和手机端适配。
9. 不要只写文档不写代码。
10. 不要写无法运行的伪代码。

请现在开始执行。

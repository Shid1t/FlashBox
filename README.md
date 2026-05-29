# FlashBox 闪念盒

一个极简的三端灵感记录应用，支持 Web、桌面端和手机端。

## 功能特性

- 快速记录文字想法
- 粘贴链接自动生成链接卡片
- 上传图片生成图片卡片
- 瀑布流卡片展示
- 分类和标签管理
- 收藏和归档功能
- 搜索和筛选
- 响应式布局
- 深色模式支持
- PWA 支持
- Tauri 桌面端

## 技术栈

### 前端
- Vue 3 + TypeScript
- Vite
- Pinia
- Vue Router
- Tailwind CSS
- Axios

### 桌面端
- Tauri

### 后端
- Python FastAPI
- SQLAlchemy
- SQLite (开发环境) / PostgreSQL (生产环境)
- Alembic
- JWT 认证

## 项目结构

```
FlashBox闪念盒/
├── backend/          # 后端 FastAPI 应用
│   ├── app/
│   │   ├── api/      # API 路由
│   │   ├── core/     # 核心配置
│   │   ├── models/   # 数据库模型
│   │   ├── schemas/  # Pydantic schemas
│   │   ├── services/ # 业务逻辑
│   │   └── utils/    # 工具函数
│   ├── alembic/      # 数据库迁移
│   └── requirements.txt
├── frontend/         # 前端 Vue 3 应用
│   ├── src/
│   │   ├── api/      # API 客户端
│   │   ├── components/ # 组件
│   │   ├── layouts/  # 布局
│   │   ├── pages/    # 页面
│   │   ├── router/   # 路由
│   │   ├── stores/   # Pinia stores
│   │   └── types/    # TypeScript 类型
│   └── package.json
├── desktop/          # Tauri 桌面端
│   └── src-tauri/
└── README.md
```

## 快速开始

### 1. 后端启动

```bash
cd backend

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 初始化数据库
alembic upgrade head

# 启动后端服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端启动后访问：http://localhost:8000/docs

### 2. 前端启动

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端启动后访问：http://localhost:3000

### 3. 桌面端启动（可选）

```bash
cd frontend

# 安装 Tauri CLI
npm install -D @tauri-apps/cli

# 启动桌面端
npm run tauri dev
```

## 测试账号

注册新账号即可使用，或使用以下测试账号：

- 邮箱：test@example.com
- 密码：password123

## API 文档

启动后端后访问：http://localhost:8000/docs

## 已完成功能

1. 用户注册/登录
2. JWT 鉴权
3. 创建卡片（文字/链接/图片）
4. 卡片列表（瀑布流）
5. 卡片详情
6. 编辑卡片
7. 删除卡片（软删除）
8. 收藏/取消收藏
9. 归档/取消归档
10. 分类管理（CRUD）
11. 标签管理（CRUD）
12. 给卡片设置分类和标签
13. 上传图片
14. 粘贴链接保存
15. 简单链接解析
16. 搜索卡片
17. 按分类/标签筛选
18. 响应式布局
19. 深色模式
20. PWA 配置
21. Tauri 桌面端基础结构

## 未完成功能

1. 视频链接识别（YouTube/Bilibili/抖音）
2. 复杂链接解析（Open Graph）
3. 全局快捷键
4. 系统托盘
5. 剪贴板监听
6. 离线同步
7. 多语言支持

## 下一步建议

1. 完善链接预览功能
2. 添加视频卡片支持
3. 实现全局快捷键
4. 优化移动端体验
5. 添加数据导出功能
6. 实现多设备同步

## License

MIT

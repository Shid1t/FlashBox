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
- PostgreSQL
- Alembic
- JWT 认证

## 项目结构

```
FlashBox闪念盒/
├── backend/          # 后端 FastAPI 应用
├── frontend/         # 前端 Vue 3 应用
├── desktop/          # Tauri 桌面端
├── docker-compose.yml
├── README.md
└── FlashBox闪念盒.md  # 需求文档
```

## 快速开始

### 1. 启动数据库

```bash
docker-compose up -d
```

### 2. 启动后端

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. 启动前端

```bash
cd frontend
npm install
npm run dev
```

### 4. 启动桌面端（可选）

```bash
cd desktop/src-tauri
cargo tauri dev
```

## API 文档

启动后端后访问：http://localhost:8000/docs

## License

MIT

# 收好 (Shouhao)

> AI 驱动的碎片信息自动整理工具 — 个人 RAG 知识库

把链接、文件、随手记丢进去，AI 自动分类、摘要、关联——让你「收了就能用」，告别「收藏 = 埋葬」。

## 技术栈

| 层 | 选型 |
|---|---|
| 前端 Web | Vue 3 + Vite + TailwindCSS |
| 前端小程序 | uni-app (Vue 3) |
| 后端 | Python FastAPI |
| 数据库 | PostgreSQL 16 + pgvector |
| 缓存/队列 | Redis + Celery |
| LLM | 豆包 API（主力）/ DeepSeek（备选） |
| 存储 | 阿里云 OSS |
| 部署 | Docker Compose on 阿里云 |

## 项目结构

```
shouhao/
├── docs/                    # 产品文档
│   ├── PRD.md               # 产品需求文档
│   ├── MVP-任务清单.md        # 开发任务清单
│   └── 技术架构文档.md        # 技术架构（含 ADR）
├── prototype/               # 产品原型
│   └── index.html           # 高保真交互原型
├── backend/                 # FastAPI 后端
│   ├── src/
│   │   ├── modules/         # 7 个业务模块
│   │   └── shared/          # 共享层（DB/LLM/队列/存储）
│   ├── migrations/          # 数据库迁移
│   └── docker-compose.yml
├── frontend-web/            # Vue 3 Web 应用
│   └── src/
│       ├── views/           # 5 个页面
│       ├── components/      # 4 个组件
│       ├── stores/          # Pinia 状态
│       └── api/             # API 请求层
└── frontend-miniapp/        # uni-app 微信小程序
    └── pages/               # 4 个页面
```

## 快速开始

```bash
# 后端
cd backend
cp .env.example .env  # 填入 API Key
docker compose up -d

# 前端 Web
cd frontend-web
npm install && npm run dev
```

## 文档

- [产品需求文档 (PRD)](docs/PRD.md)
- [MVP 开发任务清单](docs/MVP-任务清单.md)
- [技术架构文档](docs/技术架构文档.md)
- [Sprint 0 操作指引](docs/Sprint0-操作指引.md)

## 许可

MIT License

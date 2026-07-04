# Sprint 0 操作指引

> 以下任务需要你手动操作（涉及实名认证、付款、微信审核等），我已标注每一步的预估耗时和关键注意事项。

---

## 0.1 微信服务号申请 + 个人认证

**估时**：2 天（含审核等待） | **费用**：¥300/年

### 步骤

1. 访问 https://mp.weixin.qq.com → 点击「立即注册」→ 选择「服务号」

2. 填写基本信息：
   - 邮箱：用常用邮箱（后续接收审核通知）
   - 主体类型：**个人**
   - 姓名 + 身份证号：必须与微信支付实名一致
   - 服务号名称：**收好**（先查重，备选：收好笔记 / 收好AI）

3. 提交后等待审核（通常 1-3 个工作日）

4. 审核通过后，完成**微信认证**（¥300/年）：
   - 登录后台 → 设置 → 微信认证 → 提交认证
   - 个人主体需要：身份证正反面照片、手机号验证
   - 认证通过后获得：**消息接口权限**（接收用户转发的链接）、**模板消息权限**（回访推送）

5. 在「开发 → 基本配置」中记录：
   - AppID：`wx________________`
   - AppSecret：`________________`（仅显示一次，立即保存）
   - 配置服务器 URL + Token + EncodingAESKey（Sprint 1 部署后再配）

### ⚠️ 注意事项
- 个人主体不支持微信支付商户号——支付功能需要通过**微信小程序**的支付能力（个人小程序可开通支付）
- 如果服务号名称「收好」被占用，尝试「收好笔记」「收好AI」「收好收藏夹」
- 服务号每月只能群发 4 条消息，模板消息不受此限制

---

## 0.2 服务器 + 域名 + SSL

**估时**：0.5 天（操作）+ 15-20 工作日（备案等待） | **费用**：¥68/月（服务器）+ ¥50-80/年（域名）

### 服务器

1. 访问 https://www.aliyun.com → 产品 → 轻量应用服务器

2. 选择配置：
   - 规格：**2C4G**（¥68/月，新人首年优惠）
   - 系统：**Ubuntu 22.04**
   - 地域：**华东 1（杭州）**或**华北 2（北京）**
   - 带宽：5Mbps（够用）

3. 购买后记录：
   - 公网 IP：`____.____.____.____`
   - root 密码：（立即修改）

4. SSH 登录后初始化：
   ```bash
   ssh root@<公网IP>
   apt update && apt upgrade -y
   apt install -y docker.io docker-compose nginx certbot python3-certbot-nginx
   ```

### 域名

1. 阿里云 → 域名注册 → 搜索 `shouhao`：
   - 首选：`shouhao.app`（¥80-120/年）
   - 备选：`shouhao.cn`（¥30-50/年）、`shouhao.cc`（¥50-80/年）

2. 购买后立即提交**ICP 备案**（阿里云备案系统）：
   - 个人备案：需身份证、手持身份证照片、住址信息
   - 备案期间（15-20 工作日）用 IP 直连开发
   - 备案号下来后才能绑定域名使用微信服务号

3. DNS 解析配置（备案通过后）：
   ```
   shouhao.app    A    → <服务器公网IP>
   api.shouhao.app A   → <服务器公网IP>
   ```

### SSL 证书

备案通过后，在服务器上运行：
```bash
certbot --nginx -d shouhao.app -d api.shouhao.app
```

---

## 0.3 项目脚手架（已完成）

✅ 后端项目骨架已生成在 `/workspace/sprint0/backend/`

```bash
# 本地启动（需先安装 Docker）
cd sprint0/backend
cp .env.example .env    # 填入真实的 API Key
docker compose up -d    # 启动全部服务

# 验证
curl http://localhost:8000/health
# → {"status":"ok","version":"0.1.0"}
```

**目录结构**：
```
backend/
├── src/
│   ├── main.py                  # FastAPI 入口
│   ├── modules/
│   │   ├── auth/router.py       # 认证
│   │   ├── ingest/router.py     # 输入
│   │   ├── collection/router.py # 收藏 + 搜索 + RAG 问答
│   │   ├── ai/
│   │   │   ├── tasks_ingest.py  # AI 整理 Celery 任务
│   │   │   └── tasks_rag.py     # RAG 问答 Celery 任务
│   │   ├── revisit/tasks.py     # 回访推送任务
│   │   ├── payment/router.py    # 支付
│   │   └── user/router.py       # 用户
│   └── shared/
│       ├── config.py            # 配置管理
│       ├── database.py          # 数据库连接
│       ├── llm_client.py        # LLM 统一封装（豆包+DeepSeek）
│       ├── storage.py           # OSS 存储
│       └── queue.py             # Celery 队列
├── migrations/init.sql          # 数据库初始化脚本
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
└── .env.example
```

---

## 0.4 数据库 Schema（已完成）

✅ 完整 SQL 脚本：`backend/migrations/init.sql`

包含 7 张表 + 预置分类 + 索引 + 触发器：
- `users` — 用户
- `categories` — 5 个预置分类
- `collections` — 收藏（含 pgvector 向量字段）
- `tags` + `collection_tags` — 标签多对多
- `subscriptions` — 订阅
- `revisit_tasks` — 回访任务

执行方式：
```bash
# Docker 环境（自动执行）
docker compose up -d db  # init.sql 自动加载

# 或手动执行
psql -U shouhao -d shouhao -f migrations/init.sql
```

---

## 0.5 LLM API 接入（代码已完成，需申请 Key）

### 豆包 API（主力）

1. 访问 https://www.volcengine.com/product/doubao → 注册火山引擎账号
2. 控制台 → 模型推理 → 创建推理接入点：
   - 模型：Doubao-lite-32k（成本最低，¥0.0008/1K tokens）
   - 再创建一个：Doubao-embedding（向量化）
3. 获取 API Key → 填入 `.env`：
   ```
   DOUBAO_API_KEY=your-key-here
   DOUBAO_BASE_URL=https://ark.cn-beijing.volces.com/api/v3
   ```

### DeepSeek API（备选）

1. 访问 https://platform.deepseek.com → 注册
2. API Keys → 创建 → 填入 `.env`：
   ```
   DEEPSEEK_API_KEY=your-key-here
   ```

---

## 0.6 OSS 配置

1. 阿里云 → 对象存储 OSS → 创建 Bucket：
   - 名称：`shouhao`
   - 权限：**私有**
   - 地域：与服务器同地域（节省流量费）
2. RAM 访问控制 → 创建子账号 → 授权 OSS 读写 → 获取 AccessKey
3. 填入 `.env`：
   ```
   OSS_ACCESS_KEY=your-key
   OSS_SECRET_KEY=your-secret
   OSS_ENDPOINT=oss-cn-hangzhou.aliyuncs.com
   OSS_BUCKET=shouhao
   ```

---

## ⏭️ 下一步

Sprint 0 完成后，Sprint 1 启动信号：
- [x] 后端项目骨架可运行
- [x] 数据库 Schema 就绪
- [x] LLM 封装代码就绪
- [ ] 微信服务号审核通过
- [ ] 服务器可 SSH 登录
- [ ] 域名购买 + 备案提交
- [ ] LLM API Key 已填入 .env

**当前阻塞项**：微信审核（1-3 天）和域名备案（15-20 天）是外部依赖。备案期间可以先在本地 Docker 环境开发 Sprint 1 的核心链路（链接抓取 + AI 整理 Pipeline），等备案通过后再部署到服务器。

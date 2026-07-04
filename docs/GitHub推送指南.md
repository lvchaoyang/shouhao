# GitHub 推送指南

## 前置条件

- [x] 项目已整理到 `/workspace/shouhao-repo/`
- [ ] 你有 GitHub 账号
- [ ] 在电脑上安装了 Git 和 GitHub CLI（`gh`）

---

## 完整步骤

### 1. 告诉 git 你是谁

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"
```

### 2. 登录 GitHub CLI

```bash
gh auth login
```

按提示选择：
- GitHub.com → HTTPS → Login with a web browser → 复制验证码粘贴

### 3. 初始化仓库

```bash
cd shouhao-repo
git init
git add .
git commit -m "🎉 初始化: 收好 monorepo

- FastAPI 后端 (7 模块 + Celery + Docker)
- Vue 3 Web 前端 (5 页面 + RAG 问答)
- uni-app 微信小程序 (4 页面)
- 完整产品文档 (PRD + 技术架构 + MVP 任务清单)
- 数据库 Schema + LLM 封装层"
```

### 4. 创建 GitHub 仓库并推送

```bash
gh repo create shouhao --public --source=. --remote=origin --push
```

如果不想用 `gh`，也可以手动操作：

```bash
# 手动方式
git remote add origin https://github.com/你的用户名/shouhao.git
git branch -M main
git push -u origin main
```

### 5. 验证

```bash
gh repo view --web
```

浏览器会自动打开 `https://github.com/你的用户名/shouhao`

---

## 之后每次更新

```bash
cd shouhao-repo
git add .
git commit -m "描述你的改动"
git push
```

---

## ⚠️ 重要提醒

**在推送之前，确保 `.env` 文件中的 API Key 没有被提交！**

检查一下：
```bash
cd shouhao-repo
git status | grep .env
# 应该没有输出（.env 在 .gitignore 里）
# 只会看到 .env.example（模板文件，不含真实 Key）
```

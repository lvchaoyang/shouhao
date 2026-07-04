-- ============================================================
-- 收好 — 数据库初始化脚本
-- PostgreSQL 16 + pgvector
-- 执行: psql -U shouhao -d shouhao -f init.sql
-- ============================================================

-- 1. 扩展
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "vector";

-- ============================================================
-- 2. 用户表
-- ============================================================
CREATE TABLE IF NOT EXISTS users (
    id          UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    phone       VARCHAR(20) UNIQUE,
    wx_openid   VARCHAR(64) UNIQUE,
    wx_unionid  VARCHAR(64),
    nickname    VARCHAR(64),
    avatar_url  TEXT,
    plan        VARCHAR(16) NOT NULL DEFAULT 'free',     -- free | pro
    quota_daily INT NOT NULL DEFAULT 5,
    quota_total INT NOT NULL DEFAULT 0,
    streak_days INT NOT NULL DEFAULT 0,
    last_active DATE,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_users_phone ON users(phone);
CREATE INDEX idx_users_wx_openid ON users(wx_openid);

-- ============================================================
-- 3. 分类表（预置 5 个分类）
-- ============================================================
CREATE TABLE IF NOT EXISTS categories (
    id    SERIAL PRIMARY KEY,
    name  VARCHAR(32) NOT NULL,
    slug  VARCHAR(32) NOT NULL UNIQUE,
    icon  VARCHAR(8) NOT NULL DEFAULT '📁',
    sort  INT NOT NULL DEFAULT 0
);

INSERT INTO categories (name, slug, icon, sort) VALUES
    ('工作项目', 'work', '💼', 1),
    ('行业资讯', 'industry', '📰', 2),
    ('技术参考', 'tech', '💻', 3),
    ('个人思考', 'personal', '💭', 4),
    ('其他', 'other', '📌', 99)
ON CONFLICT (slug) DO NOTHING;

-- ============================================================
-- 4. 收藏表（核心）
-- ============================================================
CREATE TABLE IF NOT EXISTS collections (
    id            UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id       UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    category_id   INT REFERENCES categories(id),

    -- 原始信息
    source_url    TEXT,
    source_type   VARCHAR(16) NOT NULL CHECK (source_type IN ('link', 'file', 'text', 'voice')),
    title         VARCHAR(512) NOT NULL,
    raw_content   TEXT,
    file_url      TEXT,
    word_count    INT NOT NULL DEFAULT 0,

    -- AI 整理结果
    ai_summary    TEXT,
    ai_tags       TEXT[] NOT NULL DEFAULT '{}',
    ai_category   VARCHAR(32),
    ai_confidence FLOAT CHECK (ai_confidence >= 0 AND ai_confidence <= 1),

    -- 向量搜索 (pgvector)
    embedding     vector(1536),

    -- 状态
    status        VARCHAR(16) NOT NULL DEFAULT 'pending'
                      CHECK (status IN ('pending', 'processing', 'done', 'failed')),
    is_read       BOOLEAN NOT NULL DEFAULT FALSE,
    is_starred    BOOLEAN NOT NULL DEFAULT FALSE,
    is_deleted    BOOLEAN NOT NULL DEFAULT FALSE,
    error_msg     TEXT,

    -- 用户修正
    user_category VARCHAR(32),
    user_tags     TEXT[] NOT NULL DEFAULT '{}',
    user_note     TEXT,

    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 常规索引
CREATE INDEX idx_collections_user_id ON collections(user_id);
CREATE INDEX idx_collections_user_created ON collections(user_id, created_at DESC);
CREATE INDEX idx_collections_user_category ON collections(user_id, category_id);
CREATE INDEX idx_collections_status ON collections(status) WHERE status = 'pending';
CREATE INDEX idx_collections_user_read ON collections(user_id, is_read) WHERE is_read = FALSE AND is_deleted = FALSE;
CREATE INDEX idx_collections_deleted ON collections(is_deleted) WHERE is_deleted = FALSE;

-- 向量索引（IVFFlat — 数据量 >1000 条后重建为 HNSW）
-- 初始建表时不创建 IVFFlat 索引（需要数据先插入），在应用层定期重建：
--   CREATE INDEX idx_collections_embedding ON collections
--       USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);

-- ============================================================
-- 5. 标签表
-- ============================================================
CREATE TABLE IF NOT EXISTS tags (
    id        SERIAL PRIMARY KEY,
    name      VARCHAR(32) NOT NULL UNIQUE,
    usage_cnt INT NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 收藏-标签 多对多关联
CREATE TABLE IF NOT EXISTS collection_tags (
    collection_id UUID NOT NULL REFERENCES collections(id) ON DELETE CASCADE,
    tag_id        INT NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
    PRIMARY KEY (collection_id, tag_id)
);

-- ============================================================
-- 6. 订阅表
-- ============================================================
CREATE TABLE IF NOT EXISTS subscriptions (
    id                UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id           UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    plan_type         VARCHAR(16) NOT NULL CHECK (plan_type IN ('monthly', 'yearly')),
    status            VARCHAR(16) NOT NULL DEFAULT 'active'
                          CHECK (status IN ('active', 'cancelled', 'expired')),
    wx_transaction_id VARCHAR(64),
    amount            INT NOT NULL,           -- 单位：分
    start_at          TIMESTAMPTZ NOT NULL,
    expire_at         TIMESTAMPTZ NOT NULL,
    cancelled_at      TIMESTAMPTZ,
    created_at        TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_subscriptions_user ON subscriptions(user_id);
CREATE INDEX idx_subscriptions_status ON subscriptions(status);

-- ============================================================
-- 7. 回访任务表
-- ============================================================
CREATE TABLE IF NOT EXISTS revisit_tasks (
    id              UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id         UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    type            VARCHAR(16) NOT NULL CHECK (type IN ('weekly', 'daily')),
    collection_ids  UUID[] NOT NULL,
    sent_at         TIMESTAMPTZ,
    opened_at       TIMESTAMPTZ,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_revisit_user ON revisit_tasks(user_id);

-- ============================================================
-- 8. 更新触发器（自动更新 updated_at）
-- ============================================================
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_users_updated_at
    BEFORE UPDATE ON users
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_collections_updated_at
    BEFORE UPDATE ON collections
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- ============================================================
-- 9. 全文搜索辅助（中文分词用 pg_jieba 或 simple）
--    可选扩展：CREATE EXTENSION IF NOT EXISTS pg_jieba;
-- ============================================================
-- 如果安装了 pg_jieba：
-- ALTER TABLE collections ADD COLUMN search_vector tsvector;
-- CREATE INDEX idx_collections_search ON collections USING gin(search_vector);
-- CREATE TRIGGER collections_search_update
--     BEFORE INSERT OR UPDATE ON collections
--     FOR EACH ROW EXECUTE FUNCTION
--     tsvector_update_trigger(search_vector, 'public.jiebaqry', title, ai_summary);

-- ============================================================
-- 完成
-- ============================================================
-- 验证：
--   \dt+          — 列出所有表
--   \d collections — 查看收藏表结构
--   SELECT * FROM categories; — 确认预置分类

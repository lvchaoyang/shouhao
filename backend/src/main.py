"""
收好 — FastAPI 应用入口

模块化单体架构：
- 7 个业务模块（auth / ingest / ai / collection / revisit / payment / user）
- 模块间通过 shared/ 通信
- AI 整理走 Celery 异步队列
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.shared.config import settings
from src.shared.database import engine, init_db
from src.shared.queue import celery_app


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup — gracefully handle missing DB in local dev
    try:
        await init_db()
    except Exception:
        import sys
        print("[WARN] Database not available — running without DB", file=sys.stderr)
    yield
    # Shutdown
    try:
        await engine.dispose()
    except Exception:
        pass


app = FastAPI(
    title="收好 API",
    version="0.1.0",
    description="AI 驱动的碎片信息自动整理工具 — 个人 RAG 知识库",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
from src.modules.auth.router import router as auth_router
from src.modules.ingest.router import router as ingest_router
from src.modules.collection.router import router as collection_router
from src.modules.user.router import router as user_router
from src.modules.payment.router import router as payment_router

app.include_router(auth_router, prefix="/v1/auth", tags=["认证"])
app.include_router(ingest_router, prefix="/v1/ingest", tags=["输入"])
app.include_router(collection_router, prefix="/v1", tags=["收藏"])
app.include_router(user_router, prefix="/v1/user", tags=["用户"])
app.include_router(payment_router, prefix="/v1/payment", tags=["支付"])


@app.get("/health")
async def health():
    return {"status": "ok", "version": "0.1.0"}

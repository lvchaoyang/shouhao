"""收藏模块 — CRUD + 搜索 + RAG 问答 + 导出"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/collections")
async def list_collections(category: str | None = None, page: int = 1, page_size: int = 20):
    """收藏列表（分页 + 分类筛选）"""
    ...


@router.get("/collections/{collection_id}")
async def get_collection(collection_id: str):
    """收藏详情（含 AI 摘要）"""
    ...


@router.patch("/collections/{collection_id}")
async def update_collection(collection_id: str):
    """修改分类/标签/备注"""
    ...


@router.delete("/collections/{collection_id}")
async def delete_collection(collection_id: str):
    """删除收藏（软删除）"""
    ...


@router.get("/search")
async def search(q: str, top_k: int = 10):
    """自然语言搜索（仅返回列表，不做生成）"""
    ...


@router.post("/ask")
async def ask(question: str, top_k: int = 5, mode: str = "generate"):
    """RAG 生成式问答 — 检索 → LLM 生成答案 + 引用溯源"""
    ...


@router.post("/collections/{collection_id}/export")
async def export_collection(collection_id: str, format: str = "markdown"):
    """导出为 Markdown/PDF"""
    ...

"""用户模块"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/profile")
async def get_profile():
    """获取用户信息"""
    ...


@router.patch("/profile")
async def update_profile():
    """修改用户信息"""
    ...


@router.get("/stats")
async def get_stats():
    """统计数据（收藏数/分类分布/连续天数）"""
    ...


@router.get("/quota")
async def get_quota():
    """查询剩余配额"""
    ...

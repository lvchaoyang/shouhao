"""支付模块 — 微信支付订阅"""

from fastapi import APIRouter

router = APIRouter()


@router.post("/order")
async def create_order(plan_type: str):
    """创建订阅订单"""
    ...


@router.post("/notify")
async def payment_notify():
    """微信支付回调（验签）"""
    ...


@router.get("/subscription")
async def get_subscription():
    """查询订阅状态"""
    ...


@router.post("/cancel")
async def cancel_subscription():
    """取消自动续费"""
    ...

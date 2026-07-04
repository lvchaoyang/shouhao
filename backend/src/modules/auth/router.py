"""认证模块 — 手机号验证码登录 + 微信登录"""

from fastapi import APIRouter

router = APIRouter()


@router.post("/send-code")
async def send_code(phone: str):
    """发送短信验证码"""
    ...


@router.post("/login")
async def login(phone: str, code: str):
    """手机号 + 验证码登录 → JWT"""
    ...


@router.post("/wx-login")
async def wx_login(code: str):
    """微信 code 换登录态"""
    ...


@router.post("/refresh")
async def refresh_token():
    """刷新 Access Token"""
    ...


@router.post("/logout")
async def logout():
    """登出（Token 加入黑名单）"""
    ...

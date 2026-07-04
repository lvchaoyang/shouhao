"""阿里云 OSS 文件存储封装"""

from src.shared.config import settings


class OSSClient:
    """OSS 文件上传/下载（Sprint 1 实现）"""

    def __init__(self):
        self.endpoint = settings.OSS_ENDPOINT
        self.bucket = settings.OSS_BUCKET

    async def upload(self, key: str, data: bytes, content_type: str = "application/octet-stream") -> str:
        """上传文件 → 返回访问 URL"""
        # TODO: Sprint 1 实现
        ...

    async def get_signed_url(self, key: str, expires: int = 3600) -> str:
        """生成临时访问 URL"""
        # TODO: Sprint 1 实现
        ...

"""应用配置管理"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = {"env_file": ".env", "env_file_encoding": "utf-8"}

    # App
    APP_NAME: str = "收好"
    DEBUG: bool = False
    CORS_ORIGINS: list[str] = ["http://localhost:5173", "https://shouhao.app"]

    # Database
    DATABASE_URL: str = "postgresql+asyncpg://shouhao:changeme@localhost:5432/shouhao"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # JWT
    JWT_SECRET: str = "change-me-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24h
    REFRESH_TOKEN_EXPIRE_DAYS: int = 30

    # LLM — 豆包（主力）
    DOUBAO_API_KEY: str = ""
    DOUBAO_BASE_URL: str = "https://ark.cn-beijing.volces.com/api/v3"
    DOUBAO_MODEL_CHAT: str = "ep-20240601-lite-32k"       # 摘要/分类/问答
    DOUBAO_MODEL_EMBED: str = "ep-20240601-embedding"      # Embedding

    # LLM — DeepSeek（备选）
    DEEPSEEK_API_KEY: str = ""
    DEEPSEEK_BASE_URL: str = "https://api.deepseek.com/v1"
    DEEPSEEK_MODEL: str = "deepseek-chat"

    # OSS
    OSS_ACCESS_KEY: str = ""
    OSS_SECRET_KEY: str = ""
    OSS_ENDPOINT: str = "oss-cn-hangzhou.aliyuncs.com"
    OSS_BUCKET: str = "shouhao"

    # WeChat
    WX_APP_ID: str = ""
    WX_APP_SECRET: str = ""
    WX_TOKEN: str = ""
    WX_AES_KEY: str = ""

    # SMS (阿里云短信)
    SMS_ACCESS_KEY: str = ""
    SMS_SECRET_KEY: str = ""
    SMS_SIGN_NAME: str = "收好"
    SMS_TEMPLATE_CODE: str = "SMS_123456789"

    # Limits
    FREE_DAILY_INGEST: int = 5
    FREE_DAILY_ASK: int = 3
    RAG_TOP_K: int = 5
    RAG_CANDIDATE_MULTIPLIER: int = 2
    RAG_SIMILARITY_THRESHOLD: float = 0.5
    RAG_MAX_SOURCE_TOKENS: int = 4000
    RAG_MAX_ANSWER_TOKENS: int = 1024


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    TELEGRAM_BOT_TOKEN: str
    ADMIN_TELEGRAM_IDS: str = ""          # через запятую
    JWT_SECRET: str = "change-me"
    JWT_TTL_SECONDS: int = 60 * 60 * 24 * 30

    DATABASE_URL: str = "postgresql+asyncpg://pure:pure@db:5432/pure"
    REDIS_URL: str = "redis://redis:6379/0"

    MEDIA_ROOT: str = "/data/media"
    PUBLIC_MEDIA_PREFIX: str = "/media"

    BOT_MODE: str = "polling"             # polling | webhook
    WEBHOOK_URL: str = ""                 # https://domain/bot/webhook
    WEBHOOK_SECRET: str = ""

    # бизнес‑настройки (переопределяются в таблице settings / админкой)
    DEFAULT_DAILY_VIEWS: int = 30
    DEFAULT_DAILY_HEARTS: int = 10
    DEFAULT_MAX_ACTIVE_CHATS: int = 1
    DEFAULT_CHAT_TTL_HOURS: int = 24
    DEFAULT_TEMPTATION_LIMIT: int = 5
    PREMIUM_DAYS: int = 30
    ROSE_COST: int = 2                    # искры
    WINE_COST: int = 1
    STARS_PREMIUM: int = 50               # XTR за подписку
    STARS_SPARK_PACK: int = 10            # XTR за пакет искр
    STARS_SPARK_AMOUNT: int = 20          # сколько искр в пакете

    @property
    def admin_ids(self) -> list[int]:
        return [int(x) for x in self.ADMIN_TELEGRAM_IDS.split(",") if x.strip()]


settings = Settings()

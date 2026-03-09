from typing import Type

from pydantic import BaseModel, PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict

from src.core.paths import ENV_FILE
from src.infrastructure.flat.crawlers.crawler import Crawler
from src.infrastructure.flat.crawlers.immobilienscout.crawler import Immobilienscout
from src.infrastructure.flat.crawlers.immowelt.crawler import Immowelt
from src.infrastructure.flat.crawlers.wggesucht.crawler import Wggesucht


class RunConfig(BaseModel):
    host: str
    port: int

    app_path: str = 'src.main:app'
    reload: bool = True


class RedisConfig(BaseModel):
    host: str
    port: int
    db: int

    @property
    def url(self) -> str:
        return f"redis://{self.host}:{self.port}/{self.db}"


class ApiConfigV1(BaseModel):
    prefix: str = '/api/v1'


class DBConfig(BaseModel):
    url: PostgresDsn

    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 50
    max_overflow: int = 10


class CrawlConfig(BaseModel):
    model_config = SettingsConfigDict(arbitrary_types_allowed=True)
    crawlers: list[Type[Crawler]] = [Immobilienscout, Immowelt, Wggesucht]
    crawlers_map: dict[str, Type[Crawler]] = {
        Immobilienscout.NAME: Immobilienscout,
        Immowelt.NAME: Immowelt,
        Wggesucht.NAME: Wggesucht,
    }


class TelegramNotifierConfig(BaseModel):
    bot_token: str
    receiver_ids: list[int] = [1685194568, 8532754789]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        case_sensitive=False,
        env_nested_delimiter='__',
        extra='ignore'
    )
    api_v1: ApiConfigV1 = ApiConfigV1()
    crawler: CrawlConfig = CrawlConfig()

    run: RunConfig
    db: DBConfig
    redis: RedisConfig
    telegram: TelegramNotifierConfig


settings = Settings()

from enum import StrEnum

from pydantic_settings import BaseSettings


class Env(StrEnum):  # Env(str,Enum)이랑 동일
    LOCAL = "local"
    STAGE = "stage"
    PROD = "prod"


class Config(BaseSettings):
    ENV: Env = Env.LOCAL  # Env.LOCAL 이 기본값

    MYSQL_HOST: str = "localhost"
    MYSQL_PORT: int = 3306
    MYSQL_USER: str = "root"
    MYSQL_PASSWORD: str = "000112"
    MYSQL_DB: str = "when2meet_vod"
    MYSQL_CONNECT_TIMEOUT: int = 5
    CONNECTION_POOL_MAXSIZE: int = 30

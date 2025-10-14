from __future__ import annotations

from tortoise import Model, fields

from app.tortoise_models.base_model import BaseModel


class MeetingModel(BaseModel, Model):
    url_code = fields.CharField(max_length=255, unique=True)
    # varchar : 255이하는 같은 공간을 사용 / url은 unique

    class Meta:
        table = "meetings"
        # tortoise의 규칙: 테이블의 이름 명시 가능

    @classmethod
    async def create_meeting(cls, url_code: str) -> MeetingModel:
        return await cls.create(url_code=url_code)

    # -> MeetingModel 를 그냥 사용하면 오류가 발생함
    # "MeetingModel" 로 묶어주면 이 MeetingModel은 타입힌트에서만 사용 이라는 뜻
    # ""없이 from __future__ import annotations 이걸 해도 가능

    # 응집성
    # 모든 쿼리를 MeetingModel 안에 둔다

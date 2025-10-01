from typing import Annotated

from pydantic import BaseModel, Field

from app.dtos.frozen_config import FROZEN_CONFIG


class CreateMeetingResponse(BaseModel):
    model_config = FROZEN_CONFIG

    url_code: Annotated[str, Field(description="미팅 URL 코드. unqiue 합니다.")]


# Annotated
# 원래 타입과 라이브러리가 지정한 무언가를 넣을 수 있게 해줌

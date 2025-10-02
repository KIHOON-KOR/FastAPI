from tortoise import fields


class BaseModel:
    id = fields.BigIntField(primary_key=True)
    # fields.IntField(primary_key=True) 이라면 int의 max값은 21억
    # 트래픽이 많은 서비스는 이 값을 넘을 기낭성이 높음
    # 넘을경우 오버플로우가 아닌 insert자체가 안됨
    # 유저가 생성하는 데이터는 BigIntField하는게 좋음
    created_at = fields.DatetimeField(auto_now_add=True)
    # auto_now_add : 생성된 시점을 자동으로 저장함

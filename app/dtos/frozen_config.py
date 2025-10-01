from pydantic import ConfigDict

FROZEN_CONFIG = ConfigDict(frozen=True)
# frozen -> 얼어있다
# 얼어있는 객체 -> 생성 이후에는 변경불가능
# immutable

# my_set = frozenset()
# my_set.add() # frozenset는 변경 불가 = add같은거 안됨

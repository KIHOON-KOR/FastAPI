my_int: int = 1  # Literal : 단순 값

my_str: str = "abc"

my_list: list[str] = ["abc", "def"]

my_tuple: tuple[str, str] = ("abc", "def")

my_dict: dict[str, int] = {"a": 1, "b": 2}

or_type_list: list[str | int] = ["a", 1]  # str 이거나 int

or_type_list1: list[int] = [False, True, 123]
# True False boolean은 int가 부모여서 가능

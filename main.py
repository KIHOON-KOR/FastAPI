from fastapi import FastAPI

app = FastAPI()


# list,dict,tuple,set = collection 자료
@app.get("/")
async def root() -> dict[str, str]:  # collection은 내용물의 타입힌팅도 해야함
    return {"message": "Hello World"}


@app.get("/hello/{name}")
async def say_hello(name: str) -> dict[str, str]:
    return {"message": f"Hello {name}"}

from app import app

if __name__ == "__main__":
    # __name__ == "__main__" 의미 :
    # python asgi.py를 실행했을때 if 밑에 부분이 실행됨
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
